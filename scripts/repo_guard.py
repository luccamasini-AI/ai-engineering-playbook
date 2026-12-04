"""Pre-push repository security, hygiene, MLOps, and privacy guard.

Scans a target directory (excluding its root `.git/` folder) for:
1. Leaked credentials and real `.env` files.
2. Forbidden environment/build/bloat artifacts and nested `.git/` folders.
3. Versioned ML model weight binaries that belong in Releases/Model Registries.
4. Files exceeding the configured size cap (default: 5 MB).
5. Academic PII patterns (e.g., FIAP RM numbers) in public text/code files.

Usage:
    python scripts/repo_guard.py <target_directory> [--max-mb 5]
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

FORBIDDEN_DIRECTORIES = frozenset(
    {
        ".git",
        ".venv",
        "venv",
        "node_modules",
        "__pycache__",
        ".pytest_cache",
        ".ruff_cache",
        ".mypy_cache",
        ".ipynb_checkpoints",
    }
)

FORBIDDEN_FILENAMES = frozenset({".env", ".DS_Store", "Thumbs.db"})

FORBIDDEN_BLOAT_EXTENSIONS = frozenset(
    {".sqlite", ".sqlite3", ".mkv", ".mp4", ".mov", ".avi", ".zip", ".rar", ".7z", ".pyc"}
)

MODEL_WEIGHT_EXTENSIONS = frozenset({".pth", ".pt", ".h5", ".ckpt", ".onnx", ".pkl"})

SCANNABLE_TEXT_EXTENSIONS = frozenset(
    {
        ".py",
        ".md",
        ".txt",
        ".json",
        ".yaml",
        ".yml",
        ".html",
        ".css",
        ".js",
        ".ts",
        ".tsx",
        ".jsx",
        ".ipynb",
        ".sql",
        ".toml",
        ".cfg",
        ".ini",
        ".sh",
        ".ps1",
        ".env",
    }
)

SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("OpenAI/OpenRouter API Key", re.compile(r"sk-[A-Za-z0-9_\-]{20,}")),
    ("Google/Gemini API Key", re.compile(r"AIza[0-9A-Za-z\-_]{30,}")),
    ("GitHub Token", re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}")),
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
    (
        "Hardcoded Secret Assignment",
        re.compile(
            r"(?i)(OPENROUTER_API_KEY|OPENAI_API_KEY|GEMINI_API_KEY|GROQ_API_KEY|AWS_SECRET_ACCESS_KEY)"
            r"\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{18,}['\"]?"
        ),
    ),
)

PLACEHOLDER_MARKERS = (
    "segredo",
    "teste",
    "example",
    "your_",
    "coloque",
    "placeholder",
    "fake",
    "mock",
    "xxxx",
    "openrouter_api_key",
    "openai_api_key",
    "gemini_api_key",
)

RM_PII_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "Prefixed RM identifier",
        re.compile(r"\bRM\s*[:=\-]?\s*['\"]?\d{5,6}['\"]?\b", re.IGNORECASE),
    ),
    (
        "Structured RM field (JSON/YAML)",
        re.compile(r"['\"]?rm['\"]?\s*[:=]\s*['\"]\d{5,6}['\"]", re.IGNORECASE),
    ),
    (
        "Parenthesized RM after name",
        re.compile(r"\b[A-ZÀ-Ý][a-zà-ý]{2,}\s*\(\s*(?:RM\s*)?5\d{5}\s*\)"),
    ),
    (
        "Bare RM in team/member list",
        re.compile(r"(?m)^\s*['\"]?\s*[-*•]\s*[A-ZÀ-Ý][A-Za-zÀ-ÿ\s]{3,50}\s+5\d{5}\b"),
    ),
)


@dataclass(frozen=True)
class AuditFinding:
    category: str
    relative_path: str
    detail: str


def is_placeholder_value(matched_text: str) -> bool:
    lowered = matched_text.lower()
    return any(marker in lowered for marker in PLACEHOLDER_MARKERS)


def scan_text_content(file_path: Path, relative_path: str) -> list[AuditFinding]:
    findings: list[AuditFinding] = []
    try:
        content = file_path.read_text(encoding="utf-8", errors="ignore")
    except OSError as error:
        return [AuditFinding("READ_ERROR", relative_path, str(error))]

    for secret_name, regex in SECRET_PATTERNS:
        for match in regex.finditer(content):
            matched_value = match.group(0)
            if is_placeholder_value(matched_value):
                continue
            redacted = f"{matched_value[:8]}... (len={len(matched_value)})"
            findings.append(AuditFinding("SECRET", relative_path, f"{secret_name}: {redacted}"))

    for pattern_label, rm_regex in RM_PII_PATTERNS:
        if rm_regex.search(content):
            findings.append(AuditFinding("PII_RM", relative_path, f"Numeric FIAP RM detected ({pattern_label})"))
            break

    return findings


def scan_repository(target_root: Path, max_file_bytes: int) -> list[AuditFinding]:
    if not target_root.exists() or not target_root.is_dir():
        raise FileNotFoundError(f"Target directory does not exist: {target_root}")

    findings: list[AuditFinding] = []

    for current_dir, dir_names, file_names in os.walk(target_root):
        current_path = Path(current_dir)
        is_repo_root = current_path == target_root

        # Skip only the top-level repository .git directory; flag any nested .git or junk dir.
        for dir_name in list(dir_names):
            if is_repo_root and dir_name == ".git":
                dir_names.remove(dir_name)
                continue
            if dir_name in FORBIDDEN_DIRECTORIES:
                rel_dir = (current_path / dir_name).relative_to(target_root).as_posix()
                findings.append(AuditFinding("FORBIDDEN_DIR", rel_dir, f"Prohibited directory '{dir_name}'"))
                dir_names.remove(dir_name)

        for file_name in file_names:
            file_path = current_path / file_name
            rel_file = file_path.relative_to(target_root).as_posix()
            extension = file_path.suffix.lower()

            if file_name in FORBIDDEN_FILENAMES or file_name.startswith("~$"):
                findings.append(AuditFinding("FORBIDDEN_FILE", rel_file, f"Prohibited filename '{file_name}'"))

            if extension in MODEL_WEIGHT_EXTENSIONS:
                findings.append(
                    AuditFinding("ML_WEIGHT_IN_GIT", rel_file, f"Model weight '{extension}' belongs in Releases/Registry")
                )
            elif extension in FORBIDDEN_BLOAT_EXTENSIONS:
                findings.append(AuditFinding("BLOAT_FILE", rel_file, f"Prohibited binary/cache extension '{extension}'"))

            file_size = file_path.stat().st_size
            if file_size > max_file_bytes:
                size_mb = file_size / (1024 * 1024)
                cap_mb = max_file_bytes / (1024 * 1024)
                findings.append(AuditFinding("OVERSIZED_FILE", rel_file, f"{size_mb:.2f} MB exceeds {cap_mb:.1f} MB cap"))

            if (extension in SCANNABLE_TEXT_EXTENSIONS or file_name.lower() == ".env") and file_size <= 3 * 1024 * 1024:
                findings.extend(scan_text_content(file_path, rel_file))

    return findings


def print_report(target_root: Path, findings: Iterable[AuditFinding]) -> int:
    finding_list = list(findings)
    print(f"=== repo_guard audit: {target_root} ===")
    if not finding_list:
        print("PASS: 0 security, bloat, MLOps, or PII violations found.")
        return 0

    print(f"FAIL: {len(finding_list)} violation(s) detected:")
    for item in finding_list:
        print(f"  [{item.category}] {item.relative_path} -> {item.detail}")
    return 1


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Pre-push security, hygiene, MLOps, and PII repository scanner.")
    parser.add_argument("target", type=Path, help="Path to the repository directory to audit.")
    parser.add_argument("--max-mb", type=float, default=5.0, help="Maximum allowed file size in MB (default: 5.0).")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv if argv is not None else sys.argv[1:])
    max_file_bytes = int(args.max_mb * 1024 * 1024)
    try:
        findings = scan_repository(args.target.resolve(), max_file_bytes)
    except FileNotFoundError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    return print_report(args.target.resolve(), findings)


if __name__ == "__main__":
    raise SystemExit(main())
