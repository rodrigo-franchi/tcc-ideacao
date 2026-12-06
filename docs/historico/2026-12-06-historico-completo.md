# Histórico completo da conversa — TCC AKCIT

Data: 06/12/2026
Projeto: Especialização em Engenharia de Software — Automação e Inovação com Inteligência Artificial Generativa
Workspace: `/Users/macbookair/Desktop/workspace/tcc/1. inicio`

## 1. Objetivo inicial

O usuário informou que iniciava o TCC da pós-graduação e desejava armazenar em Markdown todos os materiais fornecidos, produzindo ao final uma proposta viável para aprovação do orientador.

Foi definido que o assistente deveria:

- preservar os materiais institucionais;
- organizar o conhecimento recebido;
- auxiliar na preparação do Stage 1 — Ideação;
- evitar afirmações sem evidência;
- preparar uma proposta científica exigente e entregável em prazo reduzido.

## 2. Materiais recebidos

### Regulamento

Foi recebido o Regulamento do Trabalho de Conclusão de Curso da AKCIT, incluindo:

- finalidade do TCC;
- composição do grupo;
- seis stages;
- quatro passos de cada gate;
- entregas finais;
- agendamento e participação;
- regras de aprovação;
- normas de formatação;
- checklist ABNT.

### Ebook TCC — Método Stage-gate

Foram recebidos o conteúdo completo e resumos das seis unidades:

- Unidade I — fundamentos e práticas da pesquisa científica;
- Unidade II — métodos de pesquisa;
- Unidade III — ética e integridade acadêmica;
- Unidade IV — método Stage-gate;
- Unidade V — adaptação do Stage-gate ao TCC;
- Unidade VI — encerramento;
- lista de abreviaturas;
- lista de figuras, quadros e tabelas;
- sumário;
- referências.

### Cronograma

Foi recebida uma imagem do cronograma da Turma 1:

- período geral: 16/11/2026 a 12/04/2027;
- pré-live: 05/11/2026;
- masterclass: 18/11/2026;
- Ideação: 16/11/2026 a 06/12/2026;
- Planejamento: 07/12/2026 a 20/12/2026 e 11/01/2027 a 17/01/2027;
- Desenvolvimento do método: 18/01/2027 a 05/02/2027;
- Resultados: 15/02/2027 a 07/03/2027;
- Redação: 08/03/2027 a 21/03/2027;
- Defesa: 22/03/2027 a 04/04/2027;
- recessos de fim de ano e Carnaval;
- entrega final visualmente indicada em 20/04/2027;
- recuperação e nova avaliação indicadas em 22/04/2027;
- divulgação do resultado em 26/04/2027;
- encerramento em 26/06/2027.

### Template oficial

Foi recebido o arquivo:

- `Stage 1 - Ideação - Proposta de pesquisa.docx`.

O template contém nove grupos principais:

1. nomes dos integrantes;
2. tema;
3. problema ou pergunta;
4. hipótese;
5. objetivo geral;
6. revisão bibliográfica;
7. formato e tipo de pesquisa;
8. método preliminar;
9. referências;
10. cronograma.

Também foi recebida uma orientação institucional informando que não há template institucional único de slides para gates e que o grupo deve apresentar os próprios entregáveis e evolução.

## 3. Decisões sobre o tema

A direção inicial escolhida foi:

- Tema: Agentes de IA aplicados à Engenharia de Software;
- Formato inicial indicado pelo usuário: artigo científico;
- Objetivo inicial: investigar agentes especializados e gates de validação.

Durante a consolidação dos materiais, foi identificado que o formato não podia ser escolhido independentemente do método. Conforme a Tabela 8 do ebook:

- pesquisa de desenvolvimento experimental corresponde a relatório técnico;
- artigo científico corresponde a revisão bibliográfica ou estudos observacionais.

Portanto, a proposta foi convertida para:

- formato: relatório técnico;
- método: pesquisa aplicada de desenvolvimento experimental.

## 4. Recorte proposto com IA-DLC

A proposta evoluiu para o seguinte problema:

> Como um framework adaptado ao modelo IA-DLC da Amazon impacta o lead time, o retrabalho e a qualidade de tarefas pequenas ou médias de desenvolvimento novo e manutenção legada, comparado ao fluxo atual assistido por agentes descentralizados?

Decisões relevantes:

- comparar tarefas pequenas ou médias do backlog;
- usar o mesmo projeto em dois contextos;
- desenvolvimento novo;
- manutenção de aplicação legada;
- comparar o fluxo atual com uma versão estruturada por IA-DLC;
- preservar o IA-DLC como objeto adaptável, não necessariamente padronizado;
- evitar personalização excessiva;
- definir lead time como métrica principal;
- medir qualidade e retrabalho como critérios de validação;
- não confundir velocidade aparente com entrega de valor.

## 5. Participantes registrados

1. Rodrigo Franchi Jacinto;
2. Daniel Fernandes Leite Gonzalez;
3. Rafael Andrade Reyes.

## 6. Hipóteses evoluídas

### Hipótese central atual

Um framework adaptado ao modelo IA-DLC da Amazon pode reduzir o lead time por meio da redução do retrabalho, conforme a expectativa associada à “regra 10 de Myers”. O efeito não é presumido e deve ser identificado sem viés em contextos de desenvolvimento novo e manutenção legada.

### Hipóteses operacionais

- H1 — desfecho: o lead time mediano pode ser menor, igual ou maior no fluxo estruturado;
- H2 — mecanismo: uma redução do lead time pode ser acompanhada ou mediada por menor retrabalho e menos ciclos de correção;
- H3 — qualidade: o framework não deve piorar testes, defeitos, regressões ou reversões de forma relevante;
- H4 — contexto: o efeito pode diferir entre novo e legado;
- H5 — viabilidade: personalizações excessivas podem neutralizar ou superar ganhos pelo custo operacional.

### Limite metodológico registrado

Nenhuma hipótese será tratada como comprovada antes da coleta e análise. Resultados positivos em velocidade não serão considerados suficientes se houver piora relevante de qualidade ou retrabalho.

## 7. Desenho experimental definido provisoriamente

### Unidade amostral

Tarefas pequenas ou médias do backlog em um projeto próprio ou licenciado.

### Tamanho inicial

Oito pares de tarefas:

- quatro de desenvolvimento novo;
- quatro de manutenção legada.

O resultado será tratado como estudo exploratório controlado, não como evidência generalizável para todas as organizações.

### Condição de linha de base

Fluxo atual assistido por:

- Copilot;
- agentes descentralizados;
- skills;
- MCPs;
- harness próprio.

### Condição experimental

Framework adaptado ao IA-DLC, com:

- compreensão;
- especificação;
- planejamento;
- implementação;
- validação;
- entrega;
- gates leves.

### Controle do experimento

- congelar projeto e commit inicial;
- congelar requisitos;
- congelar critérios de aceitação;
- emparelhar tarefas por complexidade;
- alternar ou randomizar ordem;
- fixar modelo e parâmetros sempre que possível;
- registrar timestamps;
- registrar logs e ferramentas;
- utilizar os mesmos testes;
- reportar resultados desfavoráveis;
- não alterar critérios após conhecer os resultados.

## 8. Métrica principal e desfechos

### Lead time operacional

O cronômetro começa quando requisito, contexto e critérios estão disponíveis ao executor e termina quando:

- a implementação está concluída;
- os testes definidos passam;
- correções necessárias são incorporadas;
- a tarefa é aceita.

### Métrica principal

- lead time ativo por tarefa;
- lead time mediano por contexto;
- diferença relativa entre os dois fluxos.

### Métricas secundárias

- retrabalho;
- ciclos de correção;
- testes aprovados;
- regressões;
- defeitos;
- intervenções humanas;
- tempo por etapa;
- rastreabilidade;
- custo ou consumo de modelo;
- cobertura de testes;
- ocorrências de falha crítica ou vazamento.

### Critério de sucesso

O framework será positivo somente se:

- reduzir de forma consistente o lead time sem piorar qualidade ou retrabalho;
- ou reduzir/manter lead time e melhorar simultaneamente rastreabilidade ou qualidade.

Velocidade isolada não será considerada entrega de valor se vier acompanhada de regressões ou retrabalho relevante.

## 9. Riscos identificados

- tarefas pouco comparáveis;
- efeito de aprendizagem;
- variação dos modelos;
- alterações no repositório;
- baixo tamanho amostral;
- seleção tendenciosa;
- confusão entre velocidade e qualidade;
- custo excessivo de infraestrutura;
- gates excessivos;
- vazamento de código;
- uso indevido de dados;
- falhas de rastreabilidade;
- referência bibliográfica insuficiente;
- afirmações não sustentadas sobre Myers ou IA-DLC.

## 10. Mitigações

- emparelhamento prévio;
- critérios congelados;
- piloto antes da coleta principal;
- alternância da ordem;
- versão fixa do modelo;
- repositório próprio ou licenciado;
- proteção de credenciais;
- registro completo de logs;
- validação independente por testes;
- análise separada por contexto;
- apresentação explícita das limitações;
- revisão bibliográfica baseada em fontes primárias;
- confirmação das referências antes da entrega.

## 11. Ética e integridade acadêmica

Decisões registradas:

- não há previsão de participantes humanos na configuração inicial;
- não há dados pessoais previstos;
- o projeto deverá usar código próprio, licenciado ou dados públicos;
- a necessidade de CEP será reavaliada caso o desenho incorpore participantes ou dados sensíveis;
- credenciais e dados serão protegidos;
- modelos externos não poderão receber código proprietário sem avaliação;
- hipóteses serão congeladas antes da análise;
- resultados negativos deverão ser reportados;
- uso de IA na escrita deverá ser declarado;
- o texto deverá ser revisto integralmente pelos integrantes.

## 12. Formato e estrutura

O formato atual é relatório técnico.

O método atual é pesquisa aplicada de desenvolvimento experimental.

A estrutura seguirá:

- introdução;
- contextualização;
- descrição da tecnologia ou abordagem;
- procedimentos metodológicos;
- testes e resultados;
- discussão;
- considerações finais;
- referências;
- anexos e apêndices, se necessários.

A apresentação do resultado não substituirá o relatório escrito.

## 13. Cronograma experimental compacto

- Semana 1: selecionar projeto, ambiente e referências;
- Semana 2: criar tarefas e emparelhar pares;
- Semana 3: executar piloto;
- Semana 4: ajustar protocolo e iniciar coleta;
- Semana 5: executar tarefas novas;
- Semana 6: executar tarefas legadas;
- Semana 7: concluir repetições e validar dados;
- Semana 8: analisar resultados e limitações.

## 14. Pendências críticas

Antes da entrega do Stage 1:

1. localizar documentação oficial do IA-DLC;
2. confirmar o nome, fases e licença do framework;
3. localizar fontes primárias sobre agentes de IA em engenharia de software;
4. localizar fontes sobre lead time em software;
5. confirmar a “regra 10 de Myers” com obra, edição e página;
6. escolher o projeto controlado;
7. selecionar pares de tarefas;
8. definir linha de base operacional;
9. definir modelo e parâmetros;
10. validar que o projeto não depende de dados pessoais ou CEP;
11. abrir o DOCX visualmente no Word para revisão;
12. revisar o conteúdo com os integrantes.

## 15. Arquivos gerados

### Material institucional

- `docs/akcit/01-regulamento-tcc.md`
- `docs/akcit/02-ebook-tcc-08-08-2025-doi.md`
- `docs/akcit/03-cronograma-tcc-2026-2027.md`
- `docs/akcit/04-etica-em-pesquisa.md`
- `docs/akcit/05-metodo-stage-gate.md`
- `docs/akcit/06-adaptacao-stage-gate-tcc.md`
- `docs/akcit/07-encerramento-ebook-tcc.md`
- `docs/akcit/08-sintese-executiva-ebook-tcc.md`
- `docs/akcit/09-siglas-e-sumario.md`
- `docs/akcit/10-referencias-ebook-tcc.md`

### Proposta e processo

- `docs/tcc/03-proposta-inicial.md`
- `docs/tcc/04-checklist-stage-1-ideacao.md`
- `docs/tcc/05-stage-1-proposta-pesquisa.md`
- `docs/tcc/05-stage-1-proposta-pesquisa.docx`
- `docs/tcc/06-pendencias-stage-1.md`
- `docs/tcc/07-recalibracao-proposta-ia-dlc.md`
- `docs/tcc/08-verificacao-institucional.md`
- `docs/tcc/09-texto-final-stage-1.md`
- `docs/tcc/10-auditoria-final-stage-1.md`
- `docs/tcc/11-referencia-regra-10-myers.md`

## 16. Próxima ação planejada

A próxima etapa deve ser a aquisição da documentação oficial e das referências primárias sobre IA-DLC e lead time. Somente após a revisão bibliográfica o template poderá ser considerado final para revisão humana e submissão ao Gate 1.
