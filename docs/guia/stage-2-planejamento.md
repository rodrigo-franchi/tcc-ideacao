# Stage 2 — Planejamento

**Período:** 07/12 a 20/12/2026 e 11/01 a 17/01/2027 · **Gate 2:** sexta 15/01/2027 (17/01 é domingo)
**Objetivo do gate:** projeto robusto, ajustes do Gate 1 incorporados, protocolo pré-registrado e piloto executado.

## Critério de entrada

- [x] Gate 1 desbloqueado e parecer registrado no STATUS.md.
- [x] Cada ajuste pedido no Gate 1 virou um passo abaixo (referências metodológicas no passo 1; escopo sem deploy nos passos 1 e 10; Sonar no passo 8).
- [x] Papéis A, B e C definidos (A = Rodrigo, B = Rafael, C = Daniel).

## Semana 4 (07/12–13/12) — fundação

1. [x] **C:** incorporar os ajustes do Gate 1 na proposta (`scripts/conteudo_stage1.py`): referências metodológicas, escopo só de codificação (Operations e deploy fora), SonarQube para complexidade, defeitos na suíte oculta.
2. [x] **C:** criar fork do projeto experimental, rodar a aplicação e os testes existentes; registrar versão do Node, comandos e tempo de execução em `docs/protocolo/ambiente.md`.
3. [x] **C:** rodar a suíte externa de API (Hurl) do RealWorld contra o fork. Se não rodar em até 1 dia de esforço, acionar a alternativa (full-stack-fastapi-template) e registrar a decisão.
4. [x] **C:** fixar versões: GitHub Copilot (extensão e modelo), AI-DLC (tag/commit do `awslabs/aidlc-workflows`), temperatura/parâmetros quando configuráveis.
5. [ ] **A:** rascunhar o catálogo de 8 tarefas (4 novas, 4 legadas), cada uma com enunciado v1, mudança v2 e critério de aceite, em `docs/protocolo/tarefas.md`. Rascunho pronto para revisão.
6. [ ] **B:** escrever a rubrica de revisão cega (legibilidade, aderência à arquitetura, duplicação, tratamento de erros; escala 1–5) em `docs/protocolo/rubrica.md`. Rascunho pronto para revisão.

## Semana 5 (14/12–20/12) — instrumentos

7. [ ] **A:** escrever os testes de aceitação ocultos de v1 e v2 de cada tarefa, no repositório privado `rodrigo-franchi/tcc-testes-ocultos` (o script clona só durante o `avaliar`; C não abre o repositório).
8. [x] **C:** escrever o script de execução: cria branch a partir do commit-base, registra timestamps (início, cada ciclo de correção, aceite), roda testes ocultos, mede complexidade ciclomática e cognitiva com SonarQube (ferramenta independente, pedida no Gate 1; lizard como verificação cruzada) e churn (git diff --stat), grava um CSV por execução. Nenhum token ou credencial pode aparecer nos logs ou no repositório (checklist ético).
9. [x] **C:** definir o sorteio da ordem das condições por tarefa (semente fixa) em `docs/protocolo/ordem.csv`.
10. [ ] **Todos:** redigir o protocolo de pré-registro em `docs/protocolo/pre-registro.md`: hipóteses H1–H6, métricas, timebox por execução, critério de falha, análise (Wilcoxon pareado, delta de Cliff), regra para dados faltantes. Rascunho pronto para revisão.
11. [ ] **C:** commitar o pré-registro e criar a tag `pre-registro-v1`. A partir daqui, mudanças só via `docs/protocolo/desvios.md`.

## Recesso (21/12–10/01)

Nada obrigatório. Se sobrar tempo: ler Wohlin et al. (2012), capítulos de ameaças à validade.

## Semana 6 (11/01–17/01) — piloto e gate

12. [ ] **C:** piloto com 1 tarefa nova e 1 legada nas duas condições (8 execuções contando v1 e v2). Essas tarefas não entram na amostra final, ou entram só se nada mudou no protocolo.
13. [ ] **Todos:** revisar o piloto: tempos realistas? testes ocultos justos? script registra tudo? Ajustes viram entradas em `desvios.md` e uma tag `pre-registro-v2`, se necessário.
14. [ ] **C:** preparar o template do projeto (Stage 2) e slides do Gate 2 (protocolo, piloto, riscos).
15. [ ] **C:** agendar o Gate 2 com 24 h de antecedência, de preferência com um avaliador diferente do Gate 1 (Art. 28).

## Entregáveis

- Proposta revisada com ajustes do Gate 1.
- `docs/protocolo/` com ambiente, tarefas, rubrica, pré-registro, ordem e desvios.
- Script de execução funcionando e resultados do piloto.
- Slides do Gate 2.

## Checklist do Gate 2

- [ ] Projeto experimental confirmado e rodando.
- [ ] 8 tarefas com v1, v2 e testes ocultos prontos.
- [ ] Pré-registro com tag datada anterior a qualquer execução da amostra.
- [ ] Piloto executado e lições registradas.
- [ ] Riscos atualizados (troca de modelo pelo fornecedor, limite de uso do Copilot, falta de tempo).

## Armadilhas

- Começar as execuções antes da tag do pré-registro invalida a principal defesa do desenho.
- Testes ocultos visíveis para quem executa reduzem o rigor; se for inevitável, declarar.
- Tarefas grandes demais estouram o timebox; mire em cerca de 30 min de agente por execução (máximo de 45 min), para caber nas cerca de 16 h previstas no Gate 1.

## Se ficar sozinho

C escreve tarefas e testes ocultos primeiro, commita, e só depois escreve o script; a revisão cega vira só métricas automáticas.

## Parecer

_Preencher após o Gate 2._
