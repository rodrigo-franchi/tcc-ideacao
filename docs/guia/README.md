# Guia de execução do TCC

Trilho para executar o plano da proposta (Stage 1 v2) até a defesa, sem pular etapas.

## Como usar

1. **Antes de começar cada stage**, leia o arquivo do stage e confira o **critério de entrada**. Se algum item não estiver cumprido, resolva antes de avançar.
2. **Toda segunda-feira**, abra o [STATUS.md](STATUS.md), marque o que foi feito na semana anterior e confira os passos da semana.
3. **Ao fim de cada passo**, marque o checkbox na issue do stage no GitHub (cada stage tem uma issue e uma milestone com a data do gate; veja [Milestones](https://github.com/rodrigo-franchi/tcc-ideacao/milestones)). Feche a issue quando o gate for desbloqueado.
4. **Antes do gate**, todos os itens do checklist do gate precisam estar marcados. Agende a reunião com no mínimo 24 h de antecedência (Art. 24), nunca aos domingos (Art. 26), com todos os integrantes (Art. 23).
5. **Depois do gate**, registre o parecer do avaliador na seção "Parecer" do stage e transforme cada ajuste pedido em um passo do stage seguinte.

## Stages

| Stage | Período | Gate (data-alvo) | Guia |
|---|---|---|---|
| 1. Ideação | 16/11 a 06/12/2026 | ter 08/12/2026 | [stage-1-ideacao.md](stage-1-ideacao.md) |
| 2. Planejamento | 07/12 a 20/12/2026 e 11/01 a 17/01/2027 | sex 15/01/2027 | [stage-2-planejamento.md](stage-2-planejamento.md) |
| 3. Desenvolvimento do método | 18/01 a 05/02/2027 | sex 05/02/2027 | [stage-3-metodo.md](stage-3-metodo.md) |
| 4. Resultados | 15/02 a 07/03/2027 | sex 05/03/2027 | [stage-4-resultados.md](stage-4-resultados.md) |
| 5. Redação | 08/03 a 21/03/2027 | sex 19/03/2027 | [stage-5-redacao.md](stage-5-redacao.md) |
| 6. Defesa | 22/03 a 04/04/2027 | a agendar | [stage-6-defesa.md](stage-6-defesa.md) |

Recessos: 21/12/2026 a 10/01/2027 e 08/02 a 10/02/2027 (Carnaval). Entrega inicial até 12/04/2027; entrega final em 20/04/2027.

## Papéis

| Papel | Responsabilidade | Integrante |
|---|---|---|
| A — Tarefas e testes | Catálogo de tarefas, mudanças v2, testes de aceitação ocultos | Rodrigo |
| B — Revisão cega e análise | Revisão de qualidade sem saber a condição; apoio estatístico | Rafael |
| C — Execução | Script de execução, rodadas, consolidação dos dados, redação | Daniel |

**Regra:** o executor (C) nunca vê os testes ocultos, que ficam num repositório privado do A.

**Se o grupo ficar reduzido:** cada stage tem a seção "Se ficar sozinho". A regra geral é escrever tarefas e testes **antes** de executar, com commit datado, e declarar a perda do cegamento como limitação.

## Regras que valem para todos os stages

- Nada de mudar hipóteses, métricas ou análise depois do pré-registro sem registrar o desvio em `docs/protocolo/desvios.md` (evita HARKing).
- Resultado nulo ou negativo é resultado: reporte integralmente.
- Números e citações só com fonte primária conferida.
- O regulamento exige gates com **pelo menos três professores distintos** ao longo do TCC (Art. 24, parágrafo único, e Art. 28). Ao agendar, confira quem já avaliou.
- Gate bloqueado: agende reuniões de orientação (24 h de antecedência), faça os ajustes e peça nova avaliação dentro do prazo do stage (Art. 18).
- Conformidade com o regulamento, o ebook e a ética: [conformidade.md](conformidade.md).
