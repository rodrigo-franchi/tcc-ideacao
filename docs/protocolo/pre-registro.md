# Pré-registro do experimento (rascunho, revisão de todos antes da tag `pre-registro-v1`)

Segue a estrutura de Jedlitschka, Ciolkowski e Pfahl (2008) e as diretrizes de Kitchenham et al. (2002). Depois da tag, mudanças só via `desvios.md` (NOSEK et al., 2018).

## 1. Objetivo (GQM)

Analisar o **processo AI-DLC** aplicado à codificação assistida pelo GitHub Copilot, com o propósito de **avaliar** seu efeito no **lead time, no retrabalho, na complexidade e na qualidade**, do ponto de vista de **quem desenvolve**, no contexto de **tarefas de desenvolvimento novo e de manutenção legada no RealWorld Conduit**. Escopo: só codificação; Operations e deploy ficam fora.

## 2. Hipóteses

| # | H0 | H1 (direcional) | Métrica |
|---|---|---|---|
| H1 | lead time total (v1+v2) igual | menor com AI-DLC | `lead_time_total_min` |
| H2 | lead time da v2 igual | menor com AI-DLC | `lead_time_v2_min` |
| H3 | retrabalho igual | menos ciclos e menos churn com AI-DLC | `ciclos`, `churn_linhas` |
| H4 | complexidade igual | igual ou menor com AI-DLC | `complexidade_ciclomatica`, `complexidade_cognitiva` (SonarQube) |
| H5 | — (não inferioridade) | defeitos e regressões não maiores com AI-DLC | `defeitos_ocultos`, `regressoes` |
| H6 | efeito igual entre N e L | efeito difere entre N e L (exploratória) | todas |

## 3. Variáveis

- **Independente:** condição (`controle` = Copilot em modo agente sem AI-DLC; `aidlc` = mesmo Copilot com AI-DLC v2.12.0, harness `copilot`).
- **Bloqueio:** tarefa (pareamento intra-tarefa) e fase (v1, v2).
- **Constantes:** commit-base `30b68e1`, modelo, versão do Copilot, ambiente de `ambiente.md`, enunciados de `tarefas.md`, sem busca na web.
- **Dependentes (por execução):**

| Métrica | Definição operacional | Fonte |
|---|---|---|
| `lead_time_min` | do evento `inicio` ao início da avaliação aprovada, ou seja, o momento em que o agente entregou a versão aceita; o tempo da própria avaliação não conta. Aceite entregue depois de 45 min = falha (timebox) | `eventos.jsonl` gravado pelo script; conferido com o log da sessão do agente e o histórico do git |
| `tempo_humano_min` | soma dos intervalos registrados como intervenção humana | `eventos.jsonl` |
| `ciclos` | número de avaliações com reprovação antes do aceite | `eventos.jsonl` |
| `churn_linhas` | linhas adicionadas + removidas em relação ao ponto de partida da fase, sem arquivos do AI-DLC, lockfiles e migrações geradas | `git diff --numstat` |
| `complexidade_ciclomatica`, `complexidade_cognitiva` | total do projeto (métricas `complexity` e `cognitive_complexity`) e diferença em relação ao commit-base | SonarQube Community; lizard como verificação cruzada |
| `defeitos_ocultos` | número de asserções reprovadas na suíte oculta da tarefa no estado final | Hurl |
| `regressoes` | asserções Postman aprovadas na linha de base (309) que falham no estado final | newman |
| `tokens` | quando o Copilot informar | log da sessão |

## 4. Procedimento por execução

1. `executar.py iniciar`: cria a branch `exp/<tarefa>-<condicao>-<fase>` a partir do commit-base (v1) ou da v1 final da mesma condição (v2); instala o AI-DLC só na condição `aidlc`; grava `inicio`.
2. O executor entrega ao agente apenas o enunciado da fase, sem dicas.
3. Quando o agente declarar que terminou, `executar.py avaliar` roda a suíte oculta e a regressão. Se reprovar, o executor informa ao agente só os IDs dos critérios de aceite que falharam (não o código dos testes) e começa um novo ciclo.
4. Aceite = suíte oculta 100% aprovada e nenhuma regressão. `executar.py finalizar` mede churn e complexidade e grava o CSV.
5. A mudança v2 só é revelada depois do aceite da v1 (ou do fim do timebox da v1).

## 5. Timebox e critério de falha

- **Timebox:** 45 min de relógio por execução (média esperada de 30 min; cerca de 16 h no total).
- **Falha:** estourar o timebox sem aceite. A execução é registrada como falha, com `lead_time_min = 45` (censurado) e os defeitos do estado final; a v2 parte desse estado final.
- **Erro de infraestrutura** (queda do serviço do Copilot, limite de uso, falha do Docker): a execução é repetida uma vez desde o início, com o ocorrido registrado. Nenhuma execução é descartada sem registro.

## 6. Ordem e executores

`ordem.csv`, gerado por `scripts/experimento/sortear_ordem.py` com semente `20261224`: metade das tarefas de cada tipo começa por cada condição. A mesma pessoa executa as duas condições de uma tarefa.

## 7. Análise

- Descritiva: mediana e intervalo interquartil por condição, separada por N e L; gráfico de pares por tarefa.
- Inferencial: teste de Wilcoxon pareado (WILCOXON, 1945) por tarefa, bilateral, α = 0,05, e delta de Cliff (CLIFF, 1993) como tamanho de efeito, conforme Arcuri e Briand (2011). Com n = 8 pares, o resultado é exploratório; a relevância prática é discutida pelo tamanho de efeito.
- H5 é avaliada como não inferioridade descritiva: soma de defeitos e regressões por condição.
- Resultados nulos e negativos são reportados integralmente.

## 8. Dados faltantes

- Execução com falha de timebox entra com valor censurado (45 min); a análise é repetida sem esses pares como sensibilidade.
- Se uma tarefa não puder ser executada em uma das condições, o par inteiro sai da inferencial e é relatado.
- Métrica não disponível (por exemplo, tokens) fica vazia e não é imputada.

## 9. Piloto

1 tarefa nova e 1 legada, nas duas condições e nas duas fases (8 execuções). Se nada mudar no protocolo, as tarefas entram na amostra; se mudar, são substituídas pelas reservas P-N e P-L e a mudança entra em `desvios.md` com a tag `pre-registro-v2`.
