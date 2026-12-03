# Protocolo de Desenvolvimento Assistido por IA (AI-Assisted Engineering)

Ferramentas de IA Generativa multiplicam velocidade de entrega, mas criam risco crítico de **caixa-preta (black-box engineering)** se o desenvolvedor não dominar a arquitetura gerada. Este protocolo elimina esse risco.

## 0. Bootstrap Obrigatório do Playbook (Início de Projeto e Auditorias)
- **Ativação no Passo 1:** Em todo novo projeto, imediatamente após o prompt inicial de escopo, é obrigatória a aplicação das regras deste **Playbook** (`ai-engineering-playbook`) antes da escrita de código ou criação de infraestrutura.
- **Auditoria Contínua:** Toda solicitação de auditoria de código, repositório, portfólio ou entrega deve usar este Playbook + `scripts/repo_guard.py` como régua mínima obrigatória.

## 1. Anti-Blackbox (Domínio do "Porquê")
- Nenhum código gerado ou refatorado com auxílio de IA é considerado concluído até que as decisões arquiteturais centrais sejam compreendidas e justificáveis:
  - Por que determinado banco/framework foi escolhido?
  - Quais são os modos de falha (timeout, rate limit, memória, latência) e como o código reage?
  - O que muda em custo e desempenho sob carga real?

## 2. Anti-Esquiva (Rigor de Fundamentos)
- Ao trabalhar com agentes de IA em modo mentor/revisor técnico, lacunas de fundamento não devem ser suavizadas nem ignoradas.
- Se uma decisão crítica não puder ser defendida tecnicamente, o avanço de feature deve pausar até o conceito ser consolidado.

## 3. Padrão de Entrega (Portfolio & Production Ready)
- **Problemas reais:** Evitar projetos de tutorial sem valor prático; priorizar casos de uso reais (RAG corporativo, agentes com Tool Calling, automação resiliente, monitoramento com *Human-in-the-Loop*).
- **Testes determinísticos com Mocks:** Nenhuma suíte de CI pode depender de chamadas pagas/instáveis de APIs externas de LLM.
- **Deploy e Documentação de Impacto:** Todo projeto de destaque deve possuir arquitetura visual (Mermaid), instruções reproduzíveis em poucos comandos, deploy funcional (quando aplicável) e README orientado a impacto (*Problema → Arquitetura → Resultado*).

## 4. Sabatina Técnica Pós-Entrega
Ao concluir cada projeto de destaque, gerar a **Colinha de Defesa Técnica** (ver [`technical-defense-cheatsheet-template.md`](./technical-defense-cheatsheet-template.md)) e simular questionamentos de nível Tech Lead sobre os pontos mais sensíveis da arquitetura.
