# STAGE 1 — PROPOSTA FINAL PARA PREENCHIMENTO

## 1) Tema

Agentes de inteligência artificial aplicados à Engenharia de Software — avaliação comparativa do impacto de um framework adaptado ao modelo IA-DLC da Amazon no lead time e na qualidade de tarefas de desenvolvimento de funcionalidades novas e manutenção de aplicações legadas.

## 2) Problema

Times de software já utilizam assistentes de IA, agentes descentralizados, skills, MCPs e harness próprios para planejar, implementar, testar e revisar alterações. Essa adoção ocorre de forma fragmentada e com dependência de regras implícitas, decisões locais e práticas heterogêneas entre equipes. Essa fragmentação pode aumentar retrabalho, erros de integração, falta de rastreabilidade e variabilidade no tempo necessário para entregar valor validado ao cliente.

Como resposta, esta pesquisa avaliará um framework adaptado ao modelo IA-DLC da Amazon, com etapas estruturadas de compreensão, especificação, planejamento, implementação, validação e entrega, complementadas por gates leves de controle. Personalizações serão limitadas à integração com o ambiente e às restrições do projeto, evitando burocracia excessiva.

**Pergunta norteadora:** Em um projeto de software controlado, como um framework adaptado ao modelo IA-DLC da Amazon impacta o lead time, o retrabalho e a qualidade de tarefas pequenas ou médias de desenvolvimento novo e manutenção legada, em comparação com o fluxo atual de desenvolvimento assistido por agentes descentralizados?

## 3) Hipóteses

**Hipótese central:** um framework adaptado ao modelo IA-DLC da Amazon pode reduzir o lead time por meio da redução do retrabalho, conforme a expectativa associada à regra 10 de Myers. A hipótese não presume superioridade: o efeito deverá ser identificado sem viés e comparado em contexto novo e legado.

- **H1:** o lead time mediano pode ser menor, igual ou maior no framework em relação ao fluxo atual.
- **H2:** uma possível redução do lead time pode ser acompanhada ou mediada por menor retrabalho e menos ciclos de correção.
- **H3:** o framework não piora testes aprovados, defeitos, regressões ou reversões de forma relevante.
- **H4:** o efeito pode diferir entre desenvolvimento novo e manutenção legada.
- **H5:** personalizações excessivas podem neutralizar ou superar ganhos por aumento do custo operacional.

## 4) Objetivo geral

Avaliar o impacto de um framework adaptado ao modelo IA-DLC da Amazon sobre o lead time, o retrabalho e a qualidade de tarefas pequenas ou médias de engenharia de software em aplicações novas e legadas, comparando-o ao fluxo atual assistido por agentes descentralizados.

## Objetivos específicos

1. Caracterizar o modelo IA-DLC da Amazon e identificar práticas adaptáveis sem excesso de burocracia.
2. Descrever o fluxo atual assistido por agentes descentralizados.
3. Definir um protocolo com tarefas pequenas ou médias emparelhadas por complexidade e contexto.
4. Medir lead time, retrabalho, aprovação de testes, regressões, esforço humano e rastreabilidade.
5. Comparar os resultados em desenvolvimento novo e manutenção legada.
6. Identificar condições nas quais o framework deva ser adotado, ajustado ou descartado.

## 5) Revisão bibliográfica inicial

A adoção de assistentes de IA na engenharia de software tem ampliado a capacidade de planejar, implementar, testar e revisar código. Agentes, skills e MCPs podem dividir responsabilidades e integrar ferramentas, mas sua utilização descentralizada pode produzir resultados heterogêneos, pouca rastreabilidade e conflitos de decisão. A literatura deve ser revisada para confirmar práticas de orquestração, validação, testes automatizados, manutenção legada e métricas de delivery.

O IA-DLC da Amazon será caracterizado a partir de documentação oficial e estudos disponíveis, distinguindo o processo-padrão das personalizações propostas. O estado da arte deverá sustentar a existência da lacuna entre adoção local de agentes e adoção de processos estruturados capazes de entregar valor com qualidade.

O lead time será adotado como métrica principal por representar o intervalo necessário para transformar uma demanda em entrega validada. Qualidade e segurança serão consideradas desfechos de restrição: ganhos de velocidade não serão considerados positivos se forem acompanhados por regressões, retrabalho relevante ou falhas críticas.

## 6) Formato e tipo de pesquisa

- [ ] Artigo científico
- [x] Relatório técnico
- [ ] Pesquisa documental
- [ ] Relato de caso
- [ ] Relato de experiência
- [ ] Benchmarking
- [x] Pesquisa de desenvolvimento experimental

O desenho é aplicado, explicativo e quase-experimental controlado. Trata-se de desenvolvimento experimental porque pretende criar, adaptar e avaliar uma abordagem prática para resolver um problema real de engenharia de software.

## 7) Método preliminar

### Desenho

A unidade amostral será uma tarefa pequena ou média do backlog ou criada a partir de requisitos conhecidos. O projeto inicial terá oito pares de tarefas: quatro de desenvolvimento novo e quatro de manutenção legada.

Cada par será executado nas duas condições:

- linha de base: fluxo atual assistido por Copilot, agentes descentralizados, skills, MCPs e harness próprios;
- intervenção: framework adaptado ao modelo IA-DLC, com etapas estruturadas e gates leves.

As tarefas terão requisitos, testes e critérios de aceitação congelados antes da execução. Sempre que possível, a ordem será alternada ou randomizada para reduzir efeitos de aprendizagem. Modelo, ambiente e parâmetros serão fixados.

### Desenvolvimento novo

Serão selecionadas tarefas em áreas novas do projeto, sem necessidade de compatibilidade obrigatória com interfaces legadas.

### Manutenção legada

Serão selecionadas tarefas em código existente com dependências, acoplamento ou necessidade de preservar comportamento e interfaces existentes.

### Definição operacional de lead time

O relógio começa quando o requisito, o contexto e os critérios de aceitação estão disponíveis e termina quando a implementação passa pelos testes e critérios definidos, eventuais correções são incorporadas e a tarefa é aceita.

### Métrica principal

- lead time ativo por tarefa;
- lead time mediano por contexto;
- diferença relativa entre os dois fluxos.

### Métricas secundárias

- retrabalho;
- número de ciclos de correção;
- testes aprovados;
- regressões;
- defeitos;
- intervenções humanas;
- tempo por etapa;
- rastreabilidade;
- custo ou consumo de modelo, se mensurável.

### Procedimentos

1. Selecionar projeto próprio ou licenciado e congelar commit inicial.
2. Criar catálogo de tarefas novas e legadas.
3. Definir complexidade, requisitos e critérios antes da execução.
4. Emparelhar tarefas por complexidade aproximada.
5. Congelar modelo, ambiente e parâmetros principais.
6. Executar piloto com uma tarefa nova e uma legada em ambos os fluxos.
7. Ajustar o protocolo sem alterar critérios já definidos.
8. Executar as tarefas na linha de base e na intervenção.
9. Registrar timestamps, logs, mudanças, ferramentas e intervenções.
10. Validar as implementações com os mesmos testes.
11. Analisar os resultados por contexto e por pares.
12. Reportar resultados desfavoráveis, limitações e desvios do protocolo.

### Critério de sucesso

O framework será considerado positivo apenas se reduzir consistentemente o lead time sem piorar qualidade ou retrabalho, ou se reduzir/manter o lead time e simultaneamente melhorar rastreabilidade ou qualidade. Ganhos de velocidade acompanhados de regressões relevantes não serão considerados valor efetivo.

### Plano de análise

Como a amostra preliminar será pequena, a análise combinará estatística descritiva, comparação por pares e, quando houver observações suficientes, testes não paramétricos ou intervalos de confiança apropriados. Não serão feitas afirmações de generalização além do projeto e das tarefas avaliadas.

### Riscos e mitigação

- aprendizagem entre execuções: alternar ou randomizar a ordem;
- variação do modelo: fixar modelo e parâmetros;
- seleção tendenciosa: emparelhamento prévio e critérios explícitos;
- complexidade desigual: estratificar por contexto e complexidade;
- confundir velocidade e qualidade: exigir critérios mínimos de qualidade;
- vazamento de dados: usar código próprio ou licenciado;
- excesso de burocracia: limitar gates e medir tempo por etapa;
- baixa amostra: apresentar como estudo exploratório controlado e não como evidência generalizável.

## 8) Referências

AKCIT. Trabalho de conclusão de curso: método Stage-gate®. Goiânia: AKCIT; CEIA/UFG, 2025.

BORDENS, K. S.; ABBOTT, B. B. Research design and methods: a process approach. 10. ed. Boston: McGraw-Hill Education, 2018.

MARCONI, E. M.; LAKATOS, M. A. Metodologia do trabalho científico. 9. ed. São Paulo: Atlas, 2021.

Amazon. Documentação oficial sobre IA-DLC. [Adicionar URL, título e data de acesso].

[Adicionar três a seis fontes primárias sobre agentes de IA em engenharia de software e métricas de lead time antes do envio.] 

## 9) Cronograma das Atividades

| Semana | Atividade |
|---|---|
| 1 | Selecionar projeto e ambiente; revisar IA-DLC e linha de base; congelar requisitos |
| 2 | Criar tarefas, emparelhar pares e definir critérios |
| 3 | Executar piloto em uma tarefa nova e uma legada |
| 4 | Ajustar protocolo e iniciar coleta |
| 5 | Executar tarefas novas |
| 6 | Executar tarefas legadas |
| 7 | Concluir repetições e validar dados |
| 8 | Analisar lead time, qualidade e limitações |
