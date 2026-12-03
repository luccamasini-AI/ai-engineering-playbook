# Template: Colinha de Defesa Técnica (Architecture Defense Cheat Sheet)

Utilize esta estrutura ao finalizar qualquer projeto de portfólio ou arquitetura crítica para garantir defesa verbal clara em entrevistas técnicas e revisões de design.

---

## 1. Elevator Pitch (30 Segundos — Valor de Negócio)
> *Qual problema real resolve, qual abordagem técnica foi aplicada e qual impacto prático entrega (sem jargão vazio).*

## 2. Fluxo de Dados End-to-End (Arquitetura Desenhável)
1. Entrada do usuário / evento disparador.
2. Validação e roteamento (API / contratos).
3. Camada de processamento / recuperação (Vector DB, Tools, ML Model, Banco Relacional).
4. Tratamento de erro, fallback e resposta ao cliente.

## 3. Decisões Tecnológicas e Trade-offs (O "Porquê")
- **Por que Ferramenta X em vez de Y?** (ex: FastAPI vs. Flask, Qdrant vs. Pinecone, GitHub Releases vs. Git LFS).
- **O que você mudaria se o tráfego crescesse 100x?**

## 4. Desmistificação de Conceitos-Chave
Traduzir em 2 frases diretas cada termo usado no README (ex: Injeção de Dependência, Chunking & Overlap, Busca Híbrida, Model Drift, Guard Clauses).

## 5. Top 3 Perguntas Difíceis de Tech Lead (Q&A)
1. **Resiliência:** O que acontece se a API externa der timeout, retornar `429` ou cair?
2. **Qualidade & Custo:** Como o sistema é testado em CI sem gastar créditos de API e como você controla custo/latência em produção?
3. **Limitação Conhecida:** Qual é o principal ponto fraco da versão atual e qual seria o próximo passo arquitetural?
