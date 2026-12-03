# Higiene de Repositórios, Artefatos e Prevenção de Bloat

Repositórios inchados, com lixo de ambiente ou duplicação de projetos degradam a experiência de revisão, violam limites do GitHub e sinalizam falta de disciplina operacional.

## 1. Artefatos Estritamente Proibidos no Git
- **Diretórios `.git/` aninhados** (comuns ao descompactar arquivos antigos dentro de um monorepo).
- **Ambientes e caches:** `.venv/`, `venv/`, `node_modules/`, `__pycache__/`, `.pytest_cache/`, `.ruff_cache/`, `.ipynb_checkpoints/`, `*.pyc`.
- **Bancos locais regeneráveis:** `*.sqlite`, `*.sqlite3` (ex: índices ChromaDB locais ou cópias de datasets SQLite). Devem ser reconstruídos por script/documentação.
- **Vídeos e arquivos compactados aninhados:** `*.mp4`, `*.mkv`, `*.mov`, `*.zip`, `*.rar`, `*.7z`. Vídeos de demonstração pertencem a plataformas externas (YouTube não-listado, Loom, Releases) linkadas no README.
- **Locks e metadados de SO:** `~$*`, `.DS_Store`, `Thumbs.db`.
- **Datasets e manuais de terceiros > 5 MB:** Referenciar a fonte oficial com instruções/script de download no README, evitando bloat e problemas de direitos autorais.

## 2. Política de Single Source of Truth (Zero Duplicação)
- Cada projeto ativo deve possuir **uma única fonte da verdade** no GitHub.
- Ao consolidar monorepos ou reorganizar portfólios, verificar primeiro os repositórios remotos existentes; caso um projeto já possua repositório independente de destaque, **não duplicar o código** — incluir apenas um `README.md` com referência direta ao repositório oficial e ao deploy ao vivo.

## 3. Empacotamento Limpo de Entregas (`.zip`)
- Sempre que gerar `.zip` para entregas ou distribuição, priorizar `git archive --format=zip HEAD` a partir do commit final validado (garantindo ausência de `.git/`, `.env`, caches e notas internas).
- Deletar arquivos temporários, logs e scripts descartáveis de teste imediatamente após a resolução do problema.
