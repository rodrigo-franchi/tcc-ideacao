# Plano para fechar o Stage 1 (Gate 1) com nota máxima

## 1. Diagnóstico do estado atual

| Item | Situação | Gravidade |
|---|---|---|
| DOCX | Todas as respostas aparecem **duplicadas** (texto repetido 2x em cada campo); referências e cronograma também | Crítica |
| Nome do framework | O nome oficial é **AI-DLC (AI-Driven Development Life Cycle)**, não "IA-DLC". Fases oficiais: **Inception, Construction, Operations** (não "compreensão, especificação, planejamento..."). Termos próprios: Mob Elaboration, Mob Construction, Bolts, Units of Work | Crítica (avaliador de ES percebe) |
| Revisão bibliográfica | Não cita nenhuma fonte do tema; só descreve o que "será feito" | Crítica (item obrigatório do Gate 1) |
| Referências | Só metodológicas/institucionais + placeholders "[Adicionar...]" | Crítica |
| Hipótese H1 | "pode ser menor, igual ou maior" não é hipótese testável | Alta |
| Amostra | "8 pares" (4+4) conflita com "16 observações por contexto" | Alta |
| Prazo experimental | "duas semanas", "dez semanas" e "8 semanas" no mesmo texto; cronograma de 8 semanas não casa com os Stages 3 e 4 (3 semanas cada) | Alta |
| Regra 10 de Myers | Atribuição sem obra/página; base frágil para hipótese central | Média |
| Grade de cronograma (15 semanas x Stage) | Vazia no DOCX | Média |
| Objetivos específicos | Duas listas diferentes no .md 05; DOCX não tem os específicos | Média |
| Ética em revisão bibliográfica | Seção de ética ficou dentro da revisão no .md 05 | Baixa |

## 2. Achado que fortalece muito o desenho

A AWS publicou o AI-DLC como código aberto: `awslabs/aidlc-workflows` (licença MIT-0), que roda nativamente em **GitHub Copilot**, Claude Code, Cursor, Codex CLI, Kiro etc.

Consequência: linha de base = Copilot "puro" (fluxo atual); intervenção = **o mesmo Copilot + regras do AI-DLC**. O modelo e a ferramenta ficam iguais; a única variável é o processo. Isso elimina a maior ameaça à validade (confundir efeito do processo com efeito do modelo) e deixa a "adaptação" rastreável (versão fixa do repositório + diff das customizações).

## 3. Mudanças de desenho recomendadas

1. **Mesma tarefa nas duas condições** (em vez de pares de tarefas "parecidas"): como quem implementa é o agente, cada tarefa pode ser executada a partir do mesmo commit em ambas as condições. Elimina o viés de complexidade entre pares.
2. **Contrabalanceamento entre os 3 integrantes**: quem supervisiona a tarefa X na condição A não supervisiona X na condição B (reduz aprendizagem). Um terceiro integrante faz a **revisão cega de qualidade** (não sabe qual condição gerou o PR).
3. **Amostra**: 8 tarefas (4 novas + 4 legadas) x 2 condições x 2 fases (v1 + mudança v2) = 32 execuções. Declarar como estudo exploratório.
4. **Hipóteses direcionais e testáveis** (pré-registradas):
   - H1: lead time mediano menor no AI-DLC.
   - H2: menos ciclos de retrabalho no AI-DLC (mecanismo).
   - H3 (não inferioridade): taxa de testes/defeitos não pior no AI-DLC.
   - H4: efeito difere entre novo e legado.
5. **Análise**: medianas, IQR, diferença pareada por tarefa, teste de Wilcoxon pareado + tamanho de efeito (r ou Cliff's delta), sem alegar generalização.
6. **Lead time**: separar "tempo ativo humano" de "tempo de relógio", via timestamps automáticos (commits + logs do agente).
7. **Regra 10 de Myers**: citar como heurística, apoiando em Boehm (1981) e Boehm & Basili (2001) sobre custo crescente de correção tardia; declarar que a atribuição é debatida.

## 4. Revisão bibliográfica: fontes verificadas para começar

- AWS. *AI-Driven Development Life Cycle: Reimagining Software Engineering*. AWS DevOps Blog, 31 jul. 2025.
- AWSLABS. *aidlc-workflows* (repositório GitHub, MIT-0).
- PENG, S. et al. *The Impact of AI on Developer Productivity: Evidence from GitHub Copilot*. arXiv:2302.06590, 2023. (55,8% mais rápido em tarefa controlada)
- BECKER, J. et al. (METR). *Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity*. arXiv:2507.09089, 2025. (devs experientes 19% mais lentos; contraponto que justifica a pergunta)
- JIMENEZ, C. E. et al. *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* ICLR 2024. arXiv:2310.06770.
- YANG, J. et al. *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering*. NeurIPS 2024. arXiv:2405.15793.
- HONG, S. et al. *MetaGPT: Meta Programming for a Multi-Agent Collaborative Framework*. ICLR 2024. arXiv:2308.00352.
- QIAN, C. et al. *ChatDev: Communicative Agents for Software Development*. ACL 2024. arXiv:2307.07924.
- HOU, X. et al. *Large Language Models for Software Engineering: A Systematic Literature Review*. ACM TOSEM, 2024. arXiv:2308.10620.
- FORSGREN, N.; HUMBLE, J.; KIM, G. *Accelerate*. IT Revolution, 2018. (lead time for changes como métrica DORA)
- WOHLIN, C. et al. *Experimentation in Software Engineering*. Springer, 2012. (desenho experimental e ameaças à validade)
- BOEHM, B. *Software Engineering Economics*. Prentice-Hall, 1981; BOEHM, B.; BASILI, V. Software Defect Reduction Top 10 List. *IEEE Computer*, 2001.
- MYERS, G. J. *The Art of Software Testing*. Wiley, 1979.
- FEATHERS, M. *Working Effectively with Legacy Code*. Prentice Hall, 2004. (definição operacional de legado)

Narrativa da revisão (4 parágrafos): (1) evolução assistente -> agente e evidência mista de produtividade (Peng x METR); (2) agentes e multiagentes com papéis/processo (MetaGPT, ChatDev, SWE-agent, SWE-bench); (3) AI-DLC como proposta de processo da indústria, ainda sem avaliação empírica independente conhecida (lacuna — redigir com cautela: "não foram localizados estudos..."); (4) lead time (DORA) e custo do retrabalho tardio (Boehm/Myers) como base das métricas.

## 5. Cronograma (15 semanas da grade do template)

| Semanas | Stage | Atividades |
|---|---|---|
| 1-3 (16/11-06/12) | 1 Ideação | Proposta, revisão inicial, Gate 1 |
| 4-5 (07/12-20/12) | 2 Planejamento | Escolher projeto, catálogo de 8 tarefas, protocolo pré-registrado, instalar AI-DLC fixando versão |
| 6 (11/01-17/01) | 2 Planejamento | Piloto (1 nova + 1 legada nas 2 condições), ajustes, Gate 2 |
| 7-9 (18/01-05/02) | 3 Método | Execução das 32 execuções (v1 e v2), coleta de logs |
| 10-12 (15/02-07/03) | 4 Resultados | Revisão cega de qualidade, análise estatística, Gate 4 |
| 13-14 (08/03-21/03) | 5 Redação | Relatório técnico (12-30 pág., ABNT) |
| 15 (22/03-04/04) | 6 Defesa | Apresentação + resumo expandido |

## 6. Ações para fechar o Gate 1

1. Corrigir o nome para AI-DLC e as fases oficiais.
2. Reescrever revisão bibliográfica com as fontes da seção 4 (citação autor-data ABNT).
3. Reescrever hipóteses (direcionais) e unificar amostra/prazos.
4. Gerar DOCX limpo (sem duplicação), preencher a grade de cronograma, referências ABNT em ordem alfabética.
5. Preparar slides de 10 min (roteiro já está no checklist 04).
6. Pontos a levar ao avaliador: uso de projeto próprio, tempo dos próprios pesquisadores (sem participantes externos -> sem CEP, Art. 21).

## 7. Tese da complexidade (contribuição do Rodrigo)

**Tese ampla (contextualização, não testada):** complexidade é inimiga da qualidade; ignorá-la gera retrabalho pré e pós-deploy, que explica parte relevante da diferença de velocidade entre organizações de alto e baixo desempenho.

**Recorte testável:** um início de projeto mais exigente (fase Inception do AI-DLC: requisitos, Units of Work e decisões validadas antes de codar) reduz a complexidade introduzida, o retrabalho e o lead time.

Cadeia a medir: **processo -> complexidade do código entregue -> retrabalho -> lead time**.
Novas métricas: complexidade ciclomática e cognitiva (ex.: SonarQube/lizard), churn (linhas alteradas e reescritas), nº de arquivos tocados.

Evitar comparar empresas nominalmente (ex.: Vivo) sem dados públicos; usar os grupos de desempenho do DORA.

### Fontes da tese e números (verificados na fonte primária)

| Fonte | Dado | Status |
|---|---|---|
| CISQ (2022), *The Cost of Poor Software Quality in the US* | Custo da baixa qualidade nos EUA ≥ US$ 2,41 trilhões/ano; dívida técnica acumulada ≈ US$ 1,52 trilhão | Verificado |
| Stripe (2018), *The Developer Coefficient* | Dev gasta 17,3 h/semana (de 41,1) com manutenção (debug, refatoração, código ruim) e 3,8 h com "bad code"; ≈ US$ 85 bilhões/ano de custo de oportunidade; ≈ US$ 300 bilhões de PIB perdido | Verificado |
| Tornhill & Borg (2022), *Code Red: The Business Impact of Code Quality* (TechDebt/ICSE, arXiv:2203.04374) | 39 bases de código: código de baixa qualidade tem 15x mais defeitos, 124% mais tempo para resolver issues e ciclos máximos 9x maiores | Verificado |
| NIST (2002), *The Economic Impacts of Inadequate Infrastructure for Software Testing* | Custo anual de US$ 59,5 bilhões nos EUA; US$ 22,2 bilhões evitáveis com melhor teste/detecção precoce | Verificado |
| DORA (2024), *Accelerate State of DevOps Report* | Aumento na adoção de IA associado a -1,5% de throughput e -7,2% de estabilidade de entrega; "fundamentos como lotes pequenos e testes robustos continuam cruciais" | Verificado |
| DORA (2024) | Lead time por grupo de desempenho (elite x baixo) | Confirmar valores no PDF |
| McKinsey (2020), *Tech debt: Reclaiming tech equity* | Dívida técnica ≈ 20–40% do valor do patrimônio tecnológico; 10–20% do orçamento de novos produtos desviado para dívida | Confirmar (site bloqueou acesso) |
| Brooks (1987), No Silver Bullet. *Computer*, 20(4), p. 10-19, DOI 10.1109/MC.1987.1663532 | Complexidade essencial x acidental | Verificado |
| Boehm & Basili (2001), Software Defect Reduction Top 10 List. *Computer*, 34(1), p. 135-137, DOI 10.1109/2.962984 | Corrigir após entrega pode custar ~100x mais | Verificado (referência); conferir texto |
| Ousterhout (2018/2021), *A Philosophy of Software Design* | Definição operacional de complexidade (dependências e obscuridade) | Livro |
| Moseley & Marks (2006), *Out of the Tar Pit* | Complexidade como causa raiz de problemas de software | Artigo |
| Sculley et al. (2015), *Hidden Technical Debt in Machine Learning Systems*, NeurIPS (Google) | Dívida técnica oculta em sistemas reais do Google | Verificado |
| Winters, Manshreck & Wright (2020), *Software Engineering at Google* | Sustentabilidade de código, escala e custo da mudança | Livro |

## 8. Desenho final proposto (factível em 2 meses, executável por 1 pessoa)

### Garantias de rigor
- **Testes de aceitação ocultos** escritos antes por quem não executa; avaliação binária automática.
- **Mesma tarefa, mesmo commit, mesmo modelo** nas duas condições (Copilot puro x Copilot + AI-DLC com versão fixada).
- **Protocolo pré-registrado** (commit datado no repo antes da coleta): tarefas, testes, métricas, análise e regra de parada.

### "Mudança surpresa" (teste direto da tese da complexidade)
Cada tarefa tem duas fases:
- **v1:** requisito inicial até aceite pelos testes ocultos.
- **v2:** novo requisito revelado só após aceite da v1 (simula descoberta pré/pós-deploy).

Medidas: lead time v1, lead time v2, lead time total, complexidade/churn após v1, nº de testes da v1 quebrados na v2 (regressão).
Hipótese-chave: AI-DLC pode custar mais na v1, mas reduz v2 e total.

### Amostra e esforço
- 8 tarefas (4 novas + 4 legadas) x 2 condições x 2 fases = 32 execuções, com timebox por execução.
- Execução headless via script que registra timestamps, resultado dos testes, complexidade (lizard) e diff.
- Ordem das condições alternada por tarefa.

### Papéis
| Papel | Responsável | Se ficar sozinho |
|---|---|---|
| Escrever tarefas + testes ocultos + mudança surpresa | Colega A | Rodrigo escreve tudo antes de executar (commit datado) |
| Revisão cega de qualidade + apoio à análise | Colega B | Revisão por métricas automáticas; cegamento declarado como limitação |
| Script, execuções, redação | Rodrigo | — |

### Resultados possíveis e como apresentar
- AI-DLC melhor no total: confirma a tese no recorte estudado.
- AI-DLC pior na v1 e melhor na v2: evidência de troca entre "custo inicial" e "custo de mudança".
- Sem diferença ou pior: resultado nulo discutido à luz de METR (2025) e DORA (2024); igualmente válido.
