# Stage 3 — Desenvolvimento do método (coleta)

**Período:** 18/01 a 05/02/2027 · **Gate 3:** sexta 05/02/2027
**Objetivo do gate:** método aplicado conforme o pré-registro e conjunto de dados suficiente.

## Critério de entrada

- [ ] Gate 2 desbloqueado e ajustes incorporados.
- [ ] Tag de pré-registro vigente identificada (`pre-registro-v1` ou `v2`).
- [ ] Versões do Copilot, do modelo e do AI-DLC conferidas no dia 1.

## Rotina de cada execução (C)

1. Criar branch a partir do commit-base da tarefa.
2. Rodar a condição sorteada (controle ou AI-DLC) dentro do timebox.
3. Rodar testes ocultos v1; repetir ciclos de correção até aceitar ou estourar o timebox.
4. Revelar a mudança v2 e repetir o processo na mesma branch.
5. Rodar o script de coleta (tempos, testes, complexidade, churn, regressões, intervenções, tokens).
6. Commitar o CSV da execução em `dados/brutos/` e anotar qualquer imprevisto em `docs/protocolo/desvios.md`.

## Semana 7 (18/01–24/01)

1. [ ] **C:** tarefas 1–3, nas duas condições, v1 e v2 (12 execuções).
2. [ ] **A:** acompanhar se os testes ocultos se comportam como esperado; não alterar testes já usados.
3. [ ] **B:** começar a anonimizar os diffs prontos (remover nomes de branch e artefatos do AI-DLC que revelem a condição).

## Semana 8 (25/01–31/01)

4. [ ] **C:** tarefas 4–6 (12 execuções).
5. [ ] **Todos:** reunião curta de 15 min para checar atraso; se houver, aplicar a regra de corte do pré-registro.

## Semana 9 (01/02–05/02)

6. [ ] **C:** tarefas 7–8 (8 execuções).
7. [ ] **C:** congelar os dados: tag `dados-congelados`, consolidação em `dados/consolidado.csv` e checagem de valores faltantes.
8. [ ] **C:** slides do Gate 3: execuções feitas, desvios, primeira visão descritiva (sem conclusões).
9. [ ] **C:** agendar o Gate 3 com 24 h de antecedência.

## Entregáveis

- 32 execuções registradas (ou justificativa para as faltantes).
- `dados/consolidado.csv`, `docs/protocolo/desvios.md` e slides do Gate 3.

## Checklist do Gate 3

- [ ] Todas as execuções seguem o pré-registro ou têm desvio registrado.
- [ ] Dados congelados com tag.
- [ ] Diffs anonimizados prontos para a revisão cega.

## Armadilhas

- Olhar resultados parciais e mudar a forma de conduzir uma condição: proibido; registre só como observação.
- Atualização automática do Copilot ou do modelo no meio da coleta: desativar atualizações e registrar a versão em cada CSV.
- Atraso: priorize completar pares (mesma tarefa nas duas condições) em vez de começar tarefas novas.

## Se ficar sozinho

Execute 2 tarefas por dia útil em média; a anonimização pode ser feita por script (renomear branches e remover pastas do AI-DLC).

## Parecer

_Preencher após o Gate 3._
