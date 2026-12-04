# Privacidade (PII/LGPD) e Transparência de Autoria

Repositórios públicos fazem parte da reputação profissional do engenheiro e estão indexados permanentemente por buscadores e recrutadores.

## 1. Transparência de Autoria (Projetos Solo vs. Equipe)
- **Projetos em equipe devem ser declarados como tal.** Nunca apagar créditos de colegas para apresentar um trabalho coletivo como se fosse 100% individual.
- Explicitar no README o papel técnico desempenhado e o contexto do projeto (ex: *Challenge Corporativa em Equipe — FIAP*).

## 2. Sanitização Obrigatória de Dados Pessoais de Terceiros (PII)
Antes de tornar público qualquer projeto acadêmico ou corporativo:
- **Remover identificadores pessoais de terceiros:** matrículas/RMs acadêmicos (`RM 56xxxx`), CPFs, telefones pessoais, endereços residenciais e e-mails privados sem consentimento explícito.
- **Minimização de Exposição em Perfis Públicos:** Nunca publicar informações sensíveis em perfis públicos de plataformas técnicas (como localização física/endereço ou telefone pessoal no GitHub). Expor apenas nome profissional, bio técnica e canais públicos profissionais (LinkedIn/site/e-mail profissional).
- **Preservar os créditos limpos:** manter nomes dos integrantes da equipe (ou links públicos de GitHub/LinkedIn quando autorizados), removendo os números de identificação.
- **Segregação de Repositório Privado vs. Público:** Estratégias pessoais de carreira, currículos com telefone pessoal, anotações de mentoria e diagnósticos internos de entrevista devem residir **exclusivamente em repositório privado**, nunca misturados a repositórios públicos de engenharia.

## 3. Verificação Automatizada
O scanner [`scripts/repo_guard.py`](../scripts/repo_guard.py) verifica automaticamente padrões de RMs acadêmicos em arquivos de texto, código, JSON, YAML, HTML e notebooks (`.ipynb`) antes do push — cobrindo tanto RMs com prefixo (`RM 56xxxx`) quanto campos estruturados (`"rm": "56xxxx"`, `rm: "56xxxx"`), RMs entre parênteses após nomes (`Nome (56xxxx)`) e listas de integrantes sem prefixo (`- Nome Sobrenome 56xxxx`). Para documentos estáticos em PDF já exportados, revisar a capa/folha de rosto antes de decidir pela publicação.
