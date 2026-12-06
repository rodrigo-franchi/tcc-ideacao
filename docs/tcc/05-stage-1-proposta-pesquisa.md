# STAGE 1 – IDEAÇÃO — PROPOSTA DE PESQUISA

## Discentes participantes

1. Rodrigo Franchi Jacinto
2. Daniel Fernandes Leite Gonzalez
3. Rafael Andrade Reyes

## Atividade

Elaborar uma proposta de pesquisa contendo:

- pergunta/problema de pesquisa (tema);
- hipótese, se necessária;
- objetivo geral;
- revisão bibliográfica inicial;
- formato e elementos do TCC;
- método preliminar;
- cronograma das atividades;
- referências.

## 1) Tema

Agentes de inteligência artificial aplicados à Engenharia de Software — avaliação comparativa do impacto de um framework adaptado ao modelo IA-DLC da Amazon no lead time e na qualidade de tarefas de desenvolvimento de funcionalidades novas e manutenção de aplicações legadas.

## 2) Formulação do problema

Times de software já utilizam assistentes de IA, agentes descentralizados, skills, MCPs e harness próprios para planejar, implementar, testar e revisar alterações. Essa adoção, porém, ocorre de forma fragmentada e com elevada dependência de regras implícitas, decisões humanas locais e práticas heterogêneas entre equipes. Essa fragmentação pode aumentar retrabalho, erros de integração, falta de rastreabilidade e variabilidade no tempo necessário para transformar uma demanda em valor validado para o cliente.

Como resposta, esta pesquisa investigará um framework adaptado ao modelo IA-DLC da Amazon, composto por etapas estruturadas de compreensão, especificação, planejamento, implementação, validação e entrega, com gates leves de controle. O framework será personalizado apenas no necessário para integrar-se ao ambiente do projeto, sem criar uma governança excessivamente burocrática.

A pergunta norteadora é:

> Em um projeto de software controlado, como um framework adaptado ao modelo IA-DLC da Amazon impacta o lead time, o retrabalho e a qualidade de tarefas pequenas ou médias de desenvolvimento novo e manutenção legada, em comparação com o fluxo atual de desenvolvimento assistido por agentes descentralizados?

A comparação será realizada tarefa por tarefa, usando tarefas equivalentes ou emparelhadas e critérios de aceitação definidos antes das execuções.

### Justificativa da pergunta — critérios FINER

- **Viável:** em dez semanas de experimentação e análise, é possível estudar um conjunto limitado de tarefas pequenas ou médias em um projeto próprio ou licenciado, divididas entre desenvolvimento novo e manutenção legada.
- **Interessante:** a pesquisa responde a uma dificuldade prática de organizações que já adotaram assistentes e agentes de IA, mas ainda não possuem evidência sobre o valor de uma orquestração estruturada.
- **Original:** o diferencial não está apenas na adoção de agentes, mas na comparação controlada entre orquestração descentralizada e um framework adaptado ao IA-DLC, medindo velocidade e qualidade em cenários distintos.
- **Ética:** o experimento preliminar pode utilizar código próprio ou licenciado, sem dados pessoais, com credenciais protegidas e sem participação humana necessária além dos pesquisadores.
- **Relevante:** o aumento de velocidade somente produzirá valor ao cliente se não gerar regressões, retrabalho ou risco excessivo. A pesquisa combinará lead time com medidas de qualidade e segurança.

## 3) Hipótese

Hipótese central: um framework adaptado ao modelo IA-DLC da Amazon pode reduzir o lead time por meio da redução do retrabalho, conforme a expectativa associada à regra 10 de Myers. Esta hipótese não presume superioridade do framework: o efeito deverá ser identificado sem viés e comparado em contextos de desenvolvimento novo e manutenção legada.

Hipóteses operacionais:

- **H1 — Desfecho:** o lead time mediano pode ser menor, igual ou maior no fluxo estruturado em relação ao fluxo atual assistido por agentes descentralizados.
- **H2 — Mecanismo:** uma possível redução do lead time pode ser acompanhada ou mediada por menor retrabalho e menor número de ciclos de correção.
- **H3 — Qualidade:** o framework não apresenta piora prática relevante em testes aprovados, defeitos, regressões ou reversões.
- **H4 — Contexto:** o efeito pode diferir entre desenvolvimento novo e manutenção legada.
- **H5 — Viabilidade:** personalizações excessivas podem neutralizar ou superar ganhos por aumento do custo operacional.

Nenhuma hipótese será tratada como comprovada antes dos dados. O framework será considerado positivo somente se houver benefício mensurável sem degradação relevante da qualidade. Uma redução de retrabalho sem redução correspondente de lead time não será interpretada isoladamente como melhora da entrega ao cliente.

## 4) Objetivo geral

Avaliar, em um ambiente controlado e em até duas semanas por contexto, o impacto de um framework adaptado ao modelo IA-DLC da Amazon sobre o lead time, o retrabalho e a qualidade de tarefas pequenas ou médias de engenharia de software em aplicações novas e legadas, comparando-o ao fluxo atual assistido por agentes descentralizados.

### Objetivos específicos

1. Caracterizar o processo IA-DLC da Amazon e suas atividades de planejamento, implementação e validação.
2. Selecionar um projeto de software próprio ou licenciado para tarefas de desenvolvimento novo e manutenção legada.
3. Definir tarefas comparáveis e critérios de aceitação antes das execuções.
4. Medir lead time e esforço com e sem o IA-DLC.
5. Comparar os resultados entre desenvolvimento novo e manutenção legada.
6. Registrar riscos, limitações e efeitos sobre qualidade, retrabalho e rastreabilidade.

### Objetivos específicos

1. Caracterizar o modelo IA-DLC da Amazon e identificar quais práticas podem ser adaptadas sem aumentar excessivamente o custo operacional do processo.
2. Descrever o fluxo atual de desenvolvimento assistido por agentes descentralizados, incluindo ferramentas, handoffs e gates implícitos.
3. Definir um protocolo experimental com tarefas pequenas ou médias, emparelhadas por complexidade e contexto.
4. Medir lead time, retrabalho, aprovação de testes, regressões, esforço humano e rastreabilidade.
5. Comparar os resultados separadamente para desenvolvimento novo e manutenção legada.
6. Identificar pontos fortes, limitações e condições sob as quais o framework deve ou não ser adotado.

## 5) Revisão bibliográfica inicial

> Esta seção precisa ser enriquecida antes do Gate com referências primárias recentes sobre agentes de IA, ferramentas de desenvolvimento e estudos empíricos comparativos. As fontes abaixo são base institucional; ainda não foram utilizadas para afirmar resultados de literatura.

### Considerações éticas da pesquisa

O estudo deverá utilizar somente código próprio, licenciado ou dados publicamente disponíveis com autorização compatível. Não haverá coleta prevista de dados pessoais ou participação humana na configuração inicial. Assim, não se pressupõe necessidade de avaliação pelo Comitê de Ética em Pesquisa; essa conclusão deverá ser reavaliada caso o desenho inclua participantes, dados pessoais ou dados sensíveis.

O protocolo deverá proteger credenciais, impedir vazamento de código proprietário e registrar o uso de modelos externos. Toda hipótese deverá ser definida antes da análise, sem exclusão seletiva de resultados, fabricação de dados ou apresentação parcial dos achados. As fontes e o uso de IA no processo acadêmico deverão ser transparentes, citados e revisados integralmente pelos integrantes do grupo. As fontes abaixo são base institucional; ainda não foram utilizadas para afirmar resultados de literatura.
Os princípios da pesquisa científica exigem uma pergunta bem delimitada, viável, interessante, original, ética e relevante. A escolha do método deve derivar da natureza da pergunta e ser compatível com recursos e prazo disponíveis.

A engenharia de software assistida por agentes amplia o uso de modelos generativos além da interação pontual com um assistente. Nesse cenário, agentes podem assumir papéis especializados, como planejamento, implementação, testes e revisão. No entanto, autonomia e especialização exigem mecanismos de controle, rastreabilidade e validação para reduzir alterações incorretas e alucinações.

A pesquisa será posicionada como aplicada e experimental, voltada à criação e avaliação de uma solução prática. A unidade de intervenção será um fluxo de trabalho composto por agentes e gates, enquanto o efeito observado será medido em qualidade da alteração, sucesso dos testes, regressões, rastreabilidade e esforço humano.

## 6) Formato e tipo de pesquisa

- [ ] Artigo científico
- [x] Relatório técnico
- [ ] Pesquisa documental
- [ ] Relato de caso
- [ ] Relato de experiência
- [ ] Benchmarking
- [x] Pesquisa de desenvolvimento experimental

### Justificativa da compatibilidade

O método de desenvolvimento experimental é indicado para criar, modificar ou aperfeiçoar produtos, processos ou sistemas por meio de prototipação, testes e iteração. De acordo com a Tabela 8 do ebook, esse método corresponde ao formato de relatório técnico.

## 7) Método preliminar

Este estudo será caracterizado como uma pesquisa aplicada, explicativa e quase-experimental controlada, com abordagem mista. O desenho não será um ensaio aleatório de participantes humanos. Cada tarefa será executada em uma linha de base e em uma condição experimental.

A linha de base será o fluxo atual da equipe: Copilot, agentes descentralizados, skills, MCPs e harness próprios utilizados sem o framework estruturado adaptado ao IA-DLC. A condição experimental será a execução do mesmo tipo de tarefa por um processo adaptado ao IA-DLC, com papéis especializados e gates leves para especificação, implementação, revisão e entrega.

Como o mesmo pesquisador poderá aprender entre execuções, os pares serão alternados ou randomizados quando possível. Cada tarefa iniciará no mesmo commit e terá requisitos e critérios de aceitação congelados antes da execução. O modelo, o provedor, a versão do ambiente e os principais parâmetros serão fixados sempre que possível.

### Unidade amostral e tamanho inicial

A unidade amostral será uma tarefa pequena ou média do backlog ou uma tarefa criada explicitamente a partir de requisitos conhecidos. O piloto inicial conterá oito pares de tarefas: quatro de desenvolvimento novo e quatro de manutenção legada. Cada par terá complexidade, tamanho e criticidade comparáveis.

Esse tamanho é suficiente para um estudo exploratório controlado no prazo de duas semanas de coleta, mas não será usado para alegar generalização estatística. A meta é obter pelo menos 16 observações por contexto — oito pares em cada contexto —, desde que o projeto de teste permita esse volume sem comprometer a validade.

### Etapas metodológicas

1. Selecionar um projeto próprio ou licenciado e congelar o commit inicial.
2. Criar um catálogo de tarefas novas e legadas com requisitos, restrições e critérios de aceitação.
3. Estimar complexidade por tamanho, dependências, testes e risco antes da execução.
4. Emparelhar tarefas por complexidade aproximada, sem selecionar tarefas favoráveis ao framework.
5. Congelar requisitos, testes, ambiente, modelo e principais parâmetros.
6. Executar uma tarefa na linha de base e outra semelhante na intervenção, alternando a ordem sempre que possível.
7. Utilizar um temporizador automático ou timestamps estruturados para medir cada fase.
8. Registrar prompts, decisões relevantes, chamadas de ferramentas, intervenções humanas e mudanças no repositório.
9. Validar a implementação contra o mesmo conjunto de testes e critérios de aceitação.
10. Aplicar revisão final para identificar regressões, defeitos e retrabalho.
11. Analisar resultados por contexto e comparar magnitude, dispersão e consistência entre pares.
12. Registrar limitações, desvios do protocolo e tarefas canceladas sem ocultar ocorrências desfavoráveis.

### Desenvolvimento novo

Uma tarefa nova deverá alterar uma área do projeto que não exige compatibilidade obrigatória com APIs antigas. Exemplos devem ser escolhidos somente após a seleção do projeto e podem incluir criação de uma funcionalidade pequena, endpoint, componente ou fluxo isolado.

### Manutenção legada

Uma tarefa legada deverá envolver correção ou evolução em código existente, preferencialmente com dependências, acoplamento ou testes de regressão relevantes. Serão considerados como legado módulos existentes com comportamento histórico a preservar ou interfaces a manter compatíveis.

### Ambiente e dados

- projeto de software próprio ou licenciado;
- tarefas com solução verificável;
- testes automatizados já existentes ou criados antes da intervenção;
- logs de execução dos agentes;
- diferenças geradas no repositório;
- métricas de tempo, custo e intervenções humanas;
- registros de rastreabilidade entre tarefa, alteração e teste.

### Definição operacional de lead time

O relógio inicia no momento em que o requisito completo, o contexto e os critérios de aceitação estão disponíveis ao executor. Termina quando:

- a implementação está concluída;
- os testes definidos antes da execução passam;
- os critérios de qualidade são atendidos;
- eventuais correções detectadas na validação foram incorporadas;
- a tarefa é registrada como aceita.

Lead time será medido em minutos ativos e em tempo de calendário de execução. O tempo ativo exclui pausas do pesquisador não relacionadas à tarefa. A análise principal utilizará o tempo ativo, enquanto o tempo de calendário poderá revelar gargalos de coordenação.

### Métricas principais e secundárias

**Desfecho principal**

- lead time ativo por tarefa;
- lead time mediano por contexto;
- diferença relativa mediana entre fluxos;
- proporção de tarefas concluídas antes de um limite previamente definido.

**Qualidade e segurança**

- taxa de testes aprovados;
- taxa de regressões;
- defeitos encontrados na validação externa;
- número de ciclos de correção;
- reversões ou perdas de compatibilidade;
- cobertura por tarefa, quando existente;
- ocorrências de falhas críticas de segurança;
- vazamento ou exposição de dados ou credenciais.

**Eficiência**

- retrabalho após a primeira validação;
- intervenções humanas;
- tempo por etapa;
- tempo de espera;
- custo ou consumo de modelo, se mensurável;
- quantidade de chamadas a ferramentas e agentes.

**Rastreabilidade**

- cobertura do requisito por implementação;
- cobertura por teste;
- registro de decisão entre planejamento, mudança e validação;
- presença de evidências suficientes para auditoria.

### Critério de sucesso

A adoção do framework será considerada positiva apenas quando houver:

1. redução consistente de lead time em pelo menos um dos contextos, sem piora de qualidade; ou
2. redução ou manutenção de lead time em ambos os contextos, com melhoria mensurável em rastreabilidade ou qualidade.

A pesquisa não considerará positivo um ganho de velocidade acompanhado de mais regressões, retrabalho relevante ou falha crítica. Caso não haja melhora consistente, o framework será declarado inadequado ou ineficiente para o contexto experimental.

### Grupo de controle

O grupo de controle poderá ser:

- um único agente executando a tarefa completa sem gates especializados;
- um assistente de IA sem orquestração estruturada;
- o procedimento convencional da equipe, se puder ser reproduzido e medido de forma ética.

A alternativa final dependerá da viabilidade técnica e da quantidade de tarefas disponível.

### Análise dos dados

Os dados quantitativos serão descritos por medidas adequadas à amostra e comparados entre a linha de base e o fluxo experimental. Os dados qualitativos serão utilizados para analisar causas de falhas, rastreabilidade e adequação dos gates. A análise final deve explicitar amostra, repetições, limitações e diferenças entre os modelos.

## 8) Referências

MARCONI, E. M.; LAKATOS, M. A. Metodologia do trabalho científico. 9. ed. São Paulo: Atlas, 2021.

BORDENS, K. S.; ABBOTT, B. B. Research design and methods: a process approach. 10. ed. Boston: McGraw-Hill Education, 2018.

AKCIT. Trabalho de conclusão de curso: método Stage-gate®. Goiânia: AKCIT; CEIA/UFG, 2025.

> Incluir nesta seção referências científicas primárias diretamente relacionadas a agentes de software, orquestração, avaliação empírica e engenharia de software assistida por IA. As citações do texto definitivo devem seguir a ABNT autor-data.

## 9) Cronograma das atividades

| Stage | Atividade principal | Datas |
|---|---|---|
| 1 — Ideação | Definir problema, pergunta, objetivo, método preliminar e formato | 16/11/2026 a 06/12/2026 |
| 2 — Planejamento | Refinar revisão, projeto metodológico, protocolo, recursos e instrumentos | 07/12/2026 a 20/12/2026; 11/01/2027 a 17/01/2027 |
| 3 — Desenvolvimento do método | Implementar protótipo, dados, tarefas e procedimentos de validação | 18/01/2027 a 05/02/2027 |
| 4 — Produção dos resultados | Executar experimentos, coletar e analisar dados | 15/02/2027 a 07/03/2027 |
| 5 — Redação | Consolidar introdução, método, resultados, discussão e conclusão | 08/03/2027 a 21/03/2027 |
| 6 — Defesa | Preparar defesa, resumo expandido e versão final | 22/03/2027 a 04/04/2027 |

### Observações

- Fim de ano: 21/12/2026 a 10/01/2027.
- Carnaval: 08/02/2027 a 10/02/2027.
- A entrega final prevista no cronograma visual recebido é 20/04/2027.
- A versão final deve ser entregue com pelo menos 15 dias de antecedência da data da defesa, conforme o Regulamento.

### Cronograma experimental compacto

| Semana | Foco experimental |
|---|---|
| 1 | Selecionar projeto, congelar ambiente e criar protocolo; revisar IA-DLC e linha de base |
| 2 | Selecionar, emparelhar e definir oito pares iniciais de tarefas |
| 3 | Executar piloto com uma tarefa nova e uma legada em ambos os fluxos |
| 4 | Ajustar protocolo sem alterar critérios já definidos; iniciar coleta |
| 5 | Executar tarefas de desenvolvimento novo |
| 6 | Executar tarefas de manutenção legada |
| 7 | Concluir repetições pendentes e validar dados |
| 8 | Analisar lead time, qualidade, retrabalho e limitações |

Os resultados principais devem estar disponíveis ao final da oitava semana, preservando tempo para o Stage 5 de redação dentro do cronograma institucional.
