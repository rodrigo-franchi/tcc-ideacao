# Recalibração da proposta — IA-DLC da Amazon

## Escopo definido provisoriamente

- Objeto de estudo: framework **IA-DLC da Amazon** aplicado ao desenvolvimento e à manutenção de software assistidos por IA.
- Recorte experimental: o mesmo projeto será utilizado em dois contextos:
  1. desenvolvimento de aplicação ou funcionalidade nova;
  2. manutenção de código legado.
- Comparação: antes e depois da adoção do IA-DLC, ou fluxo convencional assistido por IA versus fluxo conduzido pelo IA-DLC.
- Métrica principal candidata: lead time de desenvolvimento e manutenção.
- Métricas secundárias: tempo de ciclo por etapa, retrabalho, defeitos, taxa de aprovação dos testes, esforço humano e qualidade da entrega.

## Pergunta norteadora revisada

> Qual é o impacto da adoção do framework IA-DLC da Amazon no lead time de desenvolvimento de funcionalidades novas e na manutenção de aplicações legadas em um projeto de software controlado?

## Hipótese revisada

Hipótese central: a adoção do IA-DLC pode reduzir o lead time por meio da redução do retrabalho, conforme a expectativa associada à regra 10 de Myers. O resultado não será presumido: será necessário comparar lead time, retrabalho e qualidade antes de concluir sobre a eficácia do framework.

Hipóteses operacionais:

- o framework pode reduzir o lead time mediano em relação ao fluxo atual;
- uma possível redução pode ser parcialmente explicada por menor retrabalho e menor número de ciclos de correção;
- qualidade e regressões serão verificadas independentemente da velocidade;
- o efeito pode diferir entre desenvolvimento novo e manutenção legada;
- personalizações excessivas podem eliminar ou superar ganhos por introdução de custo operacional.

## Objetivo geral revisado

Avaliar o impacto do framework IA-DLC da Amazon no lead time e na qualidade de entregas de software em tarefas de desenvolvimento novo e manutenção legada.

## Objetivos específicos revisados

1. Caracterizar o processo IA-DLC da Amazon e suas atividades de planejamento, implementação e validação.
2. Selecionar um projeto de software próprio ou licenciado com contexto para funcionalidade nova e manutenção legada.
3. Definir tarefas comparáveis e critérios de aceitação antes das execuções.
4. Medir lead time e esforço com e sem o IA-DLC.
5. Comparar os resultados entre desenvolvimento novo e manutenção legada.
6. Registrar riscos, limitações e efeitos sobre qualidade, retrabalho e rastreabilidade.

## Definição operacional de lead time

Lead time será medido como o intervalo entre a abertura formal da tarefa e sua conclusão validada pelos critérios de aceitação.

O início ocorre no momento em que:

- a tarefa é registrada;
- o contexto está disponível;
- os critérios de aceitação são definidos.

O término ocorre quando:

- a implementação está concluída;
- os testes aprovados do protocolo são executados;
- eventuais correções da validação inicial foram incorporadas;
- o resultado foi registrado como aceito.

## Desenvolvimento novo

Será utilizada uma funcionalidade pequena ou moderada criada em uma área do projeto que não exige alterações estruturais em código legado.

Critérios candidatos:

- requisitos verificáveis;
- implementação que não mantém compatibilidade obrigatória com APIs antigas;
- testes novos definidos antes da implementação;
- ambiente e dependências controlados.

## Manutenção legada

Será utilizada uma correção ou alteração em um módulo existente com alguma das seguintes características:

- comportamento histórico a preservar;
- acoplamento existente;
- dependências antigas;
- ausência ou baixa cobertura de testes;
- necessidade de compatibilidade entre versões.

Critérios candidatos:

- comportamento atual documentado;
- requisito de alteração explícito;
- testes de regressão existentes ou produzidos antes da mudança;
- critérios de compatibilidade definidos.

## Método preliminar

Pesquisa aplicada de desenvolvimento experimental, com abordagem mista.

### Desenho experimental candidato

Haverá uma linha de base e uma condição experimental:

- **Linha de base:** fluxo convencional assistido por IA, sem a estrutura formal do IA-DLC;
- **Intervenção:** aplicação do IA-DLC da Amazon para planejar e executar as mesmas tarefas.

As tarefas serão divididas em dois estratos:

- desenvolvimento novo;
- manutenção legada.

Sempre que possível, tarefas e soluções serão comparadas em pares equivalentes ou avaliadas por critérios definidos antecipadamente.

### Sequência do experimento

1. Selecionar o projeto e definir o recorte legível.
2. Selecionar tarefas novas e legadas.
3. Criar critérios de aceitação e testes antes das execuções.
4. Fixar modelo, ferramenta, versão e configuração sempre que possível.
5. Registrar o estado inicial do repositório.
6. Executar a linha de base.
7. Executar o IA-DLC nas tarefas equivalentes.
8. Medir o lead time em tempo real ou por registros cronológicos.
9. Registrar retrabalho, testes e intervenção humana.
10. Comparar resultados por tipo de tarefa.

## Métricas

### Métrica principal

- lead time por tarefa;
- lead time mediano por tipo de contexto;
- diferença relativa entre IA-DLC e linha de base.

### Métricas secundárias

- tempo por fase do fluxo;
- tempo de implementação;
- tempo de análise;
- tempo de validação e correção;
- número de ciclos de retrabalho;
- número de intervenções humanas;
- taxa de testes aprovados;
- taxa de regressões;
- defeitos encontrados após cada execução;
- cobertura de testes;
- rastreabilidade entre tarefa, alteração e teste;
- custo e consumo de modelo, se disponível.

## Hipóteses comparativas

As hipóteses devem ser separadas por contexto:

- H1: o IA-DLC reduz o lead time em tarefas de desenvolvimento novo.
- H2: o IA-DLC reduz ou modifica o lead time em tarefas de manutenção legada.
- H3: o efeito no lead time difere entre desenvolvimento novo e manutenção legada.
- H4: a adoção do IA-DLC reduz retrabalho sem degradar qualidade.

As hipóteses finais devem ser definidas antes da coleta e acompanhadas de critérios estatísticos ou comparativos adequados à amostra.

## Controle de validade

### Variáveis controladas

- modelo de IA;
- versão do projeto;
- complexidade aproximada das tarefas;
- critérios de aceitação;
- ferramentas disponíveis;
- ambiente de execução;
- ordem de execução, quando possível.

### Principais ameaças

- diferenças naturais de complexidade entre tarefas;
- aprendizagem dos pesquisadores;
- variação dos modelos;
- alteração do repositório durante o experimento;
- tempo extra não registrado;
- seleção tendenciosa de tarefas favoráveis;
- diferença de contexto entre base nova e legado;
- falta de repetições suficientes;
- confundir produtividade aparente com qualidade real.

### Mitigações

- tarefas emparelhadas por tamanho e complexidade;
- repetição das execuções;
- ordem aleatorizada ou alternada;
- critérios definidos antes das intervenções;
- registro automático de timestamps;
- estado inicial do repositório preservado;
- uso de testes existentes e novos;
- amostras separadas por contexto;
- análise explícita das limitações.

## Compatibilidade de formato

A proposta continua sendo **relatório técnico**, pois a pesquisa é aplicada de desenvolvimento experimental.

## Referências pendentes

Antes da apresentação final do Stage 1:

- localizar documentação oficial ou técnica do framework IA-DLC;
- localizar literatura sobre lead time em engenharia de software;
- localizar estudos empíricos sobre agentes de IA em desenvolvimento e manutenção;
- verificar nomenclatura oficial, fases e nomenclatura proprietária do framework;
- confirmar licença, disponibilidade e uso permitido da metodologia.

## Itens a confirmar com o orientador

1. O IA-DLC será descrito como framework, metodologia ou processo adotado.
2. Qual parte oficial do IA-DLC poderá ser usada no desenho experimental.
3. O mesmo projeto poderá incluir tarefas novas e legadas.
4. A comparação será antes/depois ou fluxo convencional versus IA-DLC.
5. Lead time será uma métrica suficiente como desfecho principal.
6. Qual nível de amostra e repetição é viável no prazo.
