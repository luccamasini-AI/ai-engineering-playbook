# Pragmatismo de Engenharia e Desenvolvimento Orientado a Evidências

**Regra de Ouro:** O código executável, a validação técnica e as métricas empíricas **sempre precedem** apresentações executivas, documentação de marketing ou narrativas de arquitetura.

## Diretrizes Obrigatórias

1. **Zero Vaporware:** É proibido vender arquiteturas, slides ou afirmações de desempenho sem antes validar uma Prova de Conceito (PoC) executável e reproduzível.
2. **Shift-Left Técnico:** Coletar métricas reais (latência, precisão, F1-Score, taxa de erro, cobertura de testes) antes de fechar o discurso de valor de negócio.
3. **A Realidade Dita a Narrativa:** Quando os resultados técnicos forem insuficientes ou revelarem gargalos, a engenharia deve iterar ou documentar honestamente as limitações — nunca distorcer métricas para caber em uma apresentação.
4. **Complexidade Justificada (KISS vs. Skew):**
   - Começar pela arquitetura mais simples que resolva o problema com qualidade de produção.
   - Infraestrutura avançada (filas distribuídas, orquestradores pesados, microsserviços extras) só é justificada quando a solução simples comprovadamente degrada o sistema (ex: *Training-Serving Skew*, latência crítica ou gargalo mensurável de I/O).
   - Repulsa por *over-engineering*, intolerância à ingenuidade arquitetural.
