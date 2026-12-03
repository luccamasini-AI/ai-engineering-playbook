# AI Engineering Playbook

Playbook vivo de **Engenharia de Software, Segurança, MLOps, Governança e Desenvolvimento Assistido por IA**.

Diferente de guias teóricos, cada regra deste repositório nasceu de **decisões e incidentes reais de engenharia** — e é reforçada por validação automatizada ([`scripts/repo_guard.py`](./scripts/repo_guard.py)) antes de qualquer publicação.

---

## Princípio Central (Zero Vaporware)

> **Código validado, métricas empíricas e segurança operacional sempre precedem narrativa ou arquitetura de slide.**

Nenhuma diretriz aqui existe para enfeitar repositório: todo padrão documentado neste playbook é aplicado aos projetos de produção do portfólio e verificado automaticamente.

---

## Estrutura do Playbook (Subpastas Especializadas)

| Módulo | Propósito | Artefatos |
|---|---|---|
| [`standards/`](./standards/) | Qualidade de código, semântica e pragmatismo arquitetural | [`clean-code-and-semantics.md`](./standards/clean-code-and-semantics.md), [`engineering-pragmatism.md`](./standards/engineering-pragmatism.md) |
| [`security/`](./security/) | Prevenção de vazamento de segredos e higiene de artefatos | [`secret-hygiene-and-leak-prevention.md`](./security/secret-hygiene-and-leak-prevention.md), [`repository-artifact-hygiene.md`](./security/repository-artifact-hygiene.md) |
| [`mlops/`](./mlops/) | Versionamento de modelos e separação código vs. pesos binários | [`model-artifact-management.md`](./mlops/model-artifact-management.md) |
| [`governance/`](./governance/) | Privacidade (LGPD/PII), transparência de autoria e ética | [`privacy-and-attribution.md`](./governance/privacy-and-attribution.md) |
| [`agentic/`](./agentic/) | Protocolos para desenvolvimento assistido por agentes de IA | [`ai-assisted-development-protocol.md`](./agentic/ai-assisted-development-protocol.md), [`technical-defense-cheatsheet-template.md`](./agentic/technical-defense-cheatsheet-template.md) |
| [`scripts/`](./scripts/) | Automação executável de auditoria pré-push | [`repo_guard.py`](./scripts/repo_guard.py) |

---

## Validação Automatizada (`repo_guard.py`)

Execute o guardião de repositório antes de qualquer `git push` ou empacotamento de entrega:

```bash
python scripts/repo_guard.py /caminho/do/repositorio
```

O scanner verifica e bloqueia automaticamente (exit code `1`):
1. **Segredos e credenciais:** Arquivos `.env` reais, chaves OpenAI/OpenRouter (`sk-...`), Google/Gemini (`AIza...`), AWS (`AKIA...`) e tokens GitHub (`ghp_`/`gho_`).
2. **Bloat e artefatos proibidos:** Pastas `.git/` aninhadas, `.venv/`, `node_modules/`, `__pycache__/`, `.pytest_cache/`, bancos regeneráveis (`.sqlite`/`.sqlite3`), vídeos e arquivos acima do limite seguro (`5 MB` padrão).
3. **Pesos de ML no Git:** Arquivos `.pth`, `.pt`, `.h5`, `.onnx`, `.ckpt` versionados diretamente no histórico (que devem ir para GitHub Releases / Model Registry).
4. **Exposição de PII acadêmica/terceiros:** Padrões de identificadores pessoais (como RMs) em arquivos de texto/código destinados a repositórios públicos.

---

## Ciclo de Evolução Contínua (Incident-Driven Governance)

Todo alerta crítico descoberto em auditoria, revisão de código ou incidente operacional segue este fluxo eterno e obrigatório:
1. **Conter o risco imediato** (ex: revogar credencial, remover artefato, sanitizar PII).
2. **Codificar a prevenção** criando ou atualizando a regra correspondente neste playbook.
3. **Automatizar a detecção** no `repo_guard.py` sempre que o risco for verificável estaticamente.
4. **Sincronizar local e remoto** com commit e `git push` em `luccamasini-AI/ai-engineering-playbook`, mantendo o playbook global sempre atualizado para todo projeto futuro.
