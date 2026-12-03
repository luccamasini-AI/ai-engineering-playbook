# Clean Code, Semântica e Arquitetura de Produção

Código de portfólio e produção deve resistir ao escrutínio técnico de um engenheiro sênior sem depender de comentários explicando o óbvio.

## 1. Nomenclatura e Semântica
- **Nomes Intencionais:** Variáveis, classes e funções devem revelar sua intenção de negócio e domínio.
- **Auto-Documentação:** Comentários explicam exclusivamente o **"porquê"** de decisões não óbvias (trade-offs, restrições externas, workaround documentado) — nunca o "o quê" o código faz.
- **Sem Abreviações Crípticas:** Evitar nomes genéricos (`data`, `res`, `tmp`, `aux`, `mgr`) que dificultam leitura remota e manutenção.

## 2. Estrutura e Modularização (SRP & DRY)
- **Single Responsibility Principle (SRP):** Cada função e módulo executa uma única responsabilidade bem delimitada.
- **Funções Curtas e Focadas:** Se uma função exige scroll excessivo para ser compreendida, ela deve ser decomposta.
- **DRY (Don't Repeat Yourself):** Lógicas repetidas devem ser extraídas para utilitários ou serviços coesos.
- **Guard Clauses:** Tratar erros, entradas inválidas e casos de borda no início da função, evitando aninhamento profundo de `if/else`.
- **Inversão de Dependência (Interface-First):** Desacoplar serviços externos (LLMs, bancos vetoriais, APIs HTTP) por meio de contratos/interfaces abstratas, permitindo testes unitários determinísticos com *mocks* sem chamadas de rede ou custo de API.

## 3. Segurança e Tratamento de Erros
- **Error Handling Explícito:** Nunca silenciar exceções (`except: pass`). Registrar logs estruturados e traduzir falhas de serviços externos (ex: timeout, `429 Too Many Requests`) em respostas semânticas controladas (ex: HTTP `502`/`503`/`429`), nunca devolvendo `500` bruto ao cliente.
- **Validação de Entrada:** Validar e tipar rigorosamente inputs externos (ex: Pydantic em FastAPI) contra injeções e payloads malformados.
- **Eficiência em Dados:** Priorizar geradores, *lazy loading* e paginação para datasets grandes.
