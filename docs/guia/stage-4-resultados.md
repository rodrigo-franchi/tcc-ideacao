# Stage 4 — Produção dos resultados

**Período:** 15/02 a 07/03/2027 · **Gate 4:** sexta 05/03/2027
**Objetivo do gate:** análise rigorosa, válida e alinhada aos objetivos.

## Critério de entrada

- [ ] Gate 3 desbloqueado.
- [ ] `dados/consolidado.csv` congelado.
- [ ] Diffs anonimizados entregues a B.

## Semana 10 (15/02–21/02) — revisão cega

1. [ ] **B:** aplicar a rubrica a todos os diffs sem saber a condição; registrar em `dados/revisao-cega.csv`.
2. [ ] **C:** escrever o notebook/script de análise seguindo exatamente o pré-registro.

## Semana 11 (22/02–28/02) — análise

3. [ ] **C + B:** estatística descritiva (mediana, IQR) por condição, fase (v1, v2, total) e contexto (novo, legado).
4. [ ] **C + B:** Wilcoxon pareado e delta de Cliff para H1–H5; H6 como análise exploratória por contexto.
5. [ ] **C:** gráficos: lead time v1 × v2 × total por condição; complexidade × retrabalho; regressões.
6. [ ] **B:** revelar a condição e cruzar com a revisão cega.

## Semana 12 (01/03–07/03) — interpretação e gate

7. [ ] **Todos:** veredito de cada hipótese (sustentada, não sustentada, inconclusiva) com tamanho de efeito.
8. [ ] **Todos:** ameaças à validade (interna, externa, de construto, de conclusão), conforme Wohlin et al. (2012).
9. [ ] **C:** comparar com a literatura (Peng 2023, METR 2025, DORA 2024).
10. [ ] **C:** slides do Gate 4 e agendamento com 24 h de antecedência.

## Entregáveis

- Script de análise reprodutível, tabelas, gráficos e quadro de veredito das hipóteses.

## Checklist do Gate 4

- [ ] Análise igual à pré-registrada, ou desvios justificados.
- [ ] Resultados por contexto (novo e legado) separados.
- [ ] Limitações e ameaças explícitas.

## Armadilhas

- Testar hipóteses novas e apresentá-las como confirmatórias.
- Esconder resultado desfavorável.
- Falar em significância com n = 8 sem tamanho de efeito e sem cautela.

## Se ficar sozinho

Faça a revisão de qualidade com métricas automáticas (complexidade, duplicação, lint) e declare a ausência de cegamento.

## Parecer

_Preencher após o Gate 4._
