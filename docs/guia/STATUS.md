# Status do TCC

> Atualize toda segunda-feira. A sessão de lembrete lê este arquivo para montar o briefing.

**Stage atual:** 2 — Planejamento (atrasado: semanas 4 e 5 ficaram para o recesso)
**Próximo gate:** Gate 2 — sexta 15/01/2027
**Última atualização:** 24/12/2026

## Semana a semana

| Semana | Período | Stage | Foco | Situação |
|---|---|---|---|---|
| 1–3 | 16/11–06/12/2026 | 1 | Proposta, slides | concluído |
| — | 08/12/2026 | Gate 1 | Apresentação | aprovado |
| 4 | 07/12–13/12/2026 | 2 | Feedback do Gate 1, projeto, catálogo de tarefas | em andamento (recesso) |
| 5 | 14/12–20/12/2026 | 2 | Testes ocultos, script, pré-registro | em andamento (recesso) |
| — | 21/12/2026–10/01/2027 | recesso | (opcional) folga | — |
| 6 | 11/01–17/01/2027 | 2 | Piloto, ajustes, Gate 2 | pendente |
| 7 | 18/01–24/01/2027 | 3 | Execuções tarefas 1–3 | pendente |
| 8 | 25/01–31/01/2027 | 3 | Execuções tarefas 4–6 | pendente |
| 9 | 01/02–05/02/2027 | 3 | Execuções tarefas 7–8, congelamento, Gate 3 | pendente |
| — | 06/02–14/02/2027 | folga/Carnaval | — | — |
| 10 | 15/02–21/02/2027 | 4 | Revisão cega | pendente |
| 11 | 22/02–28/02/2027 | 4 | Análise estatística | pendente |
| 12 | 01/03–07/03/2027 | 4 | Interpretação, Gate 4 | pendente |
| 13 | 08/03–14/03/2027 | 5 | Redação | pendente |
| 14 | 15/03–21/03/2027 | 5 | Revisão, Gate 5 | pendente |
| 15 | 22/03–04/04/2027 | 6 | Defesa e resumo expandido | pendente |

## Pendências abertas

- [x] Projeto do experimento: RealWorld "Conduit", confirmado no Gate 1.
- [x] Incluir as referências do desenho metodológico na proposta (ajuste do Gate 1).
- [x] Validar o Conduit com a suíte Hurl do RealWorld (Stage 2, passo 3): régua decidida em 24/12 (Postman 2024 = regressão; Hurl 2026 = fonte dos testes ocultos legados).
- [ ] Revisar rascunhos de tarefas (A), rubrica (B) e pré-registro (todos) em `docs/protocolo/`.
- [ ] Escrever os testes ocultos v1/v2 (A) no repositório privado `rodrigo-franchi/tcc-testes-ocultos` (criado em 24/12, modelo em `MODELO.md`) e criar a tag `pre-registro-v1`.
- [ ] Baixar do AVA o template do Stage 2 (projeto de pesquisa).
- [ ] Registrar nome do avaliador e data exata do Gate 1 na tabela abaixo.
- [x] Papéis definidos em 24/12: A = Rodrigo, B = Rafael, C = Daniel (ver [README.md](README.md#papéis)).
- [ ] Conferir a obra original de Myers (regra de 10) ou manter só Boehm & Basili.
- [ ] Confirmar com a coordenação a data da defesa e o prazo do Art. 25 (versão final 15 dias antes).

## Pareceres dos gates

| Gate | Data | Avaliador | Decisão | Ajustes pedidos |
|---|---|---|---|---|
| 1 | 08/12/2026 (confirmar) | orientadora (registrar nome) | Aprovado | 1) Citar as referências do desenho metodológico. 2) Escopo restrito à codificação assistida pelo AI-DLC, sem deploy (Tema 3). 3) Complexidade ciclomática por ferramenta independente (ex.: Sonar). 4) Qualidade = defeitos na suíte oculta; retrabalho = mudança surpresa v2; lead time pelos timestamps de cada execução. 5) Pré-registro, mesmo modelo e commit, ordem alternada; reportar resultados nulos/negativos. 6) Amostra exploratória (32 execuções, cerca de 16 h). |

Decisões confirmadas no Gate 1: Tema 3; RealWorld "Conduit"; 32 execuções (8 tarefas × 2 condições × 2 fases); dispensa de CEP (só código aberto, sem participantes humanos).
