# Proposta Inicial do TCC

## Decisões registradas

- **Tema institucional:** Agentes de IA aplicados à Engenharia de Software.
- **Formato:** artigo científico.
- **Método orientador:** Método Stage-gate® adaptado ao TCC.
- **Status:** proposta inicial para validação do orientador; não pressupõe tema ou pergunta aprovados pela coordenação.

## Problema inicial

Equipes de engenharia de software têm adotado agentes de IA para realizar tarefas como compreensão de código, planejamento de alterações, implementação, testes e revisão. A utilização desses agentes pode aumentar a produtividade, mas também introduz riscos de alterações incorretas, ausência de rastreabilidade, consumo excessivo de contexto, alucinações e dependência insuficiente de validação humana.

Existe, portanto, uma lacuna entre a capacidade dos agentes e as práticas necessárias para integrá-los de forma controlada a fluxos reais de desenvolvimento de software.

## Possível pergunta norteadora

> Como um fluxo baseado em agentes de IA pode apoiar tarefas de engenharia de software com maior rastreabilidade, verificabilidade e qualidade das alterações, em comparação com o uso assistido não estruturado?

## Variante mais específica

> Em um projeto de software previamente selecionado, como a aplicação de agentes de IA com papéis especializados e gates de validação influencia a eficácia da implementação de alterações, a taxa de erros e o esforço humano necessário?

## Objetivo geral

Propor e avaliar um fluxo assistido por agentes de IA para apoiar tarefas de engenharia de software, com validação automatizada e supervisão humana.

## Objetivos específicos candidatos

1. Identificar tarefas e riscos recorrentes no uso de agentes de IA em engenharia de software.
2. Definir um fluxo composto por agentes especializados, ferramentas e critérios de validação.
3. Implementar ou prototipar o fluxo em um projeto de software controlado.
4. Comparar o fluxo com uma linha de base assistida por IA ou com procedimentos convencionais.
5. Avaliar qualidade das alterações, rastreabilidade, tempo, custo e esforço humano.

## Hipótese inicial

Um fluxo com papéis especializados e gates de validação produzirá alterações de maior qualidade e maior rastreabilidade do que um assistente de IA usado sem estrutura semelhante, sem aumentar significativamente o esforço humano ou o consumo de recursos.

## Produto candidato

Um protótipo e uma avaliação experimental de um orquestrador de agentes para tarefas de engenharia de software, documentados em artigo científico.

Exemplos de tarefas possíveis:

- análise e planejamento da alteração;
- implementação em código;
- geração ou atualização de testes;
- revisão estática e análise de diagnósticos;
- execução de testes;
- geração de resumo de rastreabilidade.

## Método de pesquisa candidato

**Pesquisa de desenvolvimento experimental**, apoiada por:

- revisão bibliográfica sistematizada ou revisão narrativa;
- experimento controlado em tarefas representativas;
- coleta quantitativa de tempo, custo, testes, erros e cobertura;
- avaliação qualitativa de rastreabilidade e adequação por desenvolvedores ou avaliadores.

O método final dependerá da viabilidade experimental, dos dados disponíveis e da aprovação do orientador.

## Métricas candidatas

- percentual de tarefas concluídas corretamente;
- quantidade de testes que passam;
- taxa de regressões;
- taxa de correções necessárias após revisão;
- tempo total até conclusão;
- chamadas e custo de modelos, se aplicável;
- número de intervenções humanas;
- cobertura de testes, quando pertinente;
- rastreabilidade entre requisito, alteração, teste e revisão;
- segurança e conformidade das mudanças.

## Avaliação FINER da pergunta inicial

- **Viável:** depende de um projeto de software reutilizável, ambiente controlado e métricas registradas.
- **Interessante:** pertinente à adoção prática de agentes de IA em equipes de desenvolvimento.
- **Original:** o diferencial deve estar na combinação de arquitetura, gates de validação e evidência comparativa.
- **Ética:** não exige pessoas como participantes; ainda assim, devem ser observadas licença dos dados, privacidade e integridade acadêmica.
- **Relevante:** aborda qualidade, produtividade e confiabilidade na engenharia de software assistida por IA.

## Riscos iniciais

- falta de acesso a uma base de tarefas representativas;
- dificuldade de isolar o efeito da arquitetura em relação ao modelo escolhido;
- modelos não determinísticos;
- custos de API;
- vazamento de código ou dados;
- viés na seleção das tarefas;
- confusão entre incremento de produtividade e qualidade real.

## Mitigações iniciais

- usar repositórios locais ou dados com licença compatível;
- fixar versões ou modelos sempre que possível;
- executar repetições controladas;
- publicar o protocolo e os critérios de aceitação;
- manter amostra diversa de tarefas;
- combinar métricas objetivas e avaliação humana;
- registrar todas as decisões de projeto e limitações.

## Próximos passos do Stage 1 — Ideação

1. Confirmar o contexto profissional ou acadêmico que motiva o problema.
2. Selecionar o problema mais estreito e relevante.
3. Definir a unidade de comparação e a métrica principal.
4. Identificar um repositório ou conjunto de tarefas disponível.
5. Converter a pergunta em uma hipótese observável e mensurável.
6. Redigir o escopo, a justificativa e a revisão inicial da literatura.

## Decisão ainda necessária

A pergunta anterior é inicial e ampla. Antes da redação definitiva, é necessário escolher o recorte: produtividade, qualidade, segurança, rastreabilidade ou custo de uma equipe assistida por agentes.
