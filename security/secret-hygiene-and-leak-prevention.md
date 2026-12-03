# Higiene de Segredos e Prevenção de Vazamentos (Zero Secrets in VCS)

> **Origem desta regra (Post-Mortem Real):** Em auditoria de arquivos `.zip` acadêmicos antes de consolidação em repositório público, foi detectado um arquivo `.env` contendo uma `OPENROUTER_API_KEY` real (`sk-or-...`). A auditoria impediu o vazamento público e formalizou este protocolo permanente.

## 1. Regras Inegociáveis
- **Zero Credenciais em Repositórios ou Pacotes:** Nunca commitar nem empacotar `.env`, tokens de API, chaves privadas (`.pem`, `.key`), senhas ou strings de conexão reais — nem em repositórios privados, nem em arquivos `.zip` de entrega.
- **Apenas Templates Versionados:** Versionar exclusivamente `.env.example` com placeholders explícitos e seguros (ex: `OPENAI_API_KEY=your_api_key_here`).
- **Atenção Especial a Notebooks (`.ipynb`) e Zips:** Outputs de células Jupyter e arquivos compactados frequentemente retêm variáveis sensíveis ou `.env` ocultos. Ambos devem passar obrigatoriamente por varredura automatizada antes de qualquer upload.

## 2. Gate Obrigatório Pré-Push
Antes de publicar qualquer código ou consolidar arquivos legados:
1. Garantir presença de `.gitignore` bloqueando `.env`, `.env.*` (exceto `.env.example`), `*.pem` e `*.key`.
2. Executar `python scripts/repo_guard.py <caminho>` e exigir saída limpa (`0` alertas críticos).
3. Revisar `git status` e `git diff --cached` para confirmar que nenhum arquivo inesperado entrou no stage.

## 3. Protocolo de Resposta a Incidente (Incident Response)
Se uma credencial já foi exposta em commit, push ou arquivo compartilhado:
1. **Assuma comprometimento imediato:** Deletar o arquivo em um commit posterior **não** remove a chave do histórico Git.
2. **Revogue e rotacione a chave imediatamente** no provedor (OpenAI, OpenRouter, Google AI Studio, AWS, GitHub).
3. **Limpe o histórico Git** (`git filter-repo` ou BFG) se o repositório precisar ser mantido, ou recrie o histórico limpo após a revogação.
4. **Registre a lição aprendida** fortalecendo as regras de detecção em `scripts/repo_guard.py`.
