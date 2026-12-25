"""Conteúdo único do Stage 1, usado para gerar DOCX, Markdown e slides."""

INTEGRANTES = ["Rodrigo Franchi Jacinto", "Daniel Fernandes Leite Gonzalez", "Rafael Andrade Reyes"]

TITULO = "Menos complexidade, menos retrabalho: avaliação experimental do AI-DLC em desenvolvimento novo e manutenção legada assistidos por IA"

TEMA = [
    "Tema 3 das Normas Complementares: Codificação Assistida por Inteligência Artificial Generativa (uso de GenAI para geração, complementação, explicação, revisão, refatoração ou documentação de código-fonte).",
    "Recorte: avaliação experimental do AI-DLC (AI-Driven Development Life Cycle), metodologia publicada pela Amazon Web Services (AWS, 2025), como forma de tornar mais exigente o início do desenvolvimento assistido por IA e, com isso, reduzir a complexidade acidental, o retrabalho e o lead time em tarefas de desenvolvimento novo e de manutenção de código legado.",
]

PROBLEMA = [
    "A complexidade é uma das principais causas de baixa qualidade em software. Brooks (1987) distingue a complexidade essencial, inerente ao problema, da complexidade acidental, introduzida pela forma de construir a solução; Ousterhout (2021) a define como tudo o que torna um sistema difícil de entender e de modificar. Quando essa complexidade é ignorada no início, o custo reaparece nas fases de pré e pós-implantação, na forma de retrabalho. Boehm e Basili (2001) relatam que corrigir um defeito após a entrega pode custar cerca de cem vezes mais do que corrigi-lo nas fases de requisitos e projeto, relação popularizada como “regra de 10”.",
    "Os impactos econômicos são expressivos. Estima-se que a baixa qualidade de software custe ao menos US$ 2,41 trilhões por ano aos Estados Unidos, com dívida técnica acumulada de aproximadamente US$ 1,52 trilhão (KRASNER, 2022). Desenvolvedores relatam dedicar 17,3 das 41,1 horas semanais à manutenção, depuração e correção de código ruim (STRIPE, 2018), e código de baixa qualidade apresenta 15 vezes mais defeitos e exige 124% mais tempo para resolução de demandas (TORNHILL; BORG, 2022).",
    "Assistentes e agentes de IA aceleram a produção de código, mas a evidência sobre entrega de valor é divergente: em tarefa isolada, o GitHub Copilot reduziu em 55,8% o tempo de conclusão (PENG et al., 2023), enquanto desenvolvedores experientes em projetos reais foram 19% mais lentos com IA (BECKER et al., 2025), e o relatório DORA (2024) associou o aumento da adoção de IA a uma queda estimada de 1,5% no throughput e de 7,2% na estabilidade das entregas. Uma explicação plausível é que a IA usada sem processo acelera também a produção de complexidade acidental, deslocando o custo para o retrabalho posterior.",
    "O AI-DLC propõe o caminho inverso: a IA conduz o fluxo, mas cria planos, faz perguntas de esclarecimento e só implementa após validação humana, em três fases (Inception, Construction e Operations), com contexto persistido no repositório (AWS, 2025). Não foram localizadas, até o momento, avaliações empíricas independentes dessa abordagem.",
    "Pergunta norteadora: em tarefas de desenvolvimento novo e de manutenção legada de um projeto de software de código aberto, o uso do AI-DLC sobre um mesmo assistente de IA reduz o lead time total de entrega — incluindo a absorção de uma mudança de requisito posterior —, o retrabalho e a complexidade do código, sem degradar a qualidade, em comparação com o uso do mesmo assistente sem o AI-DLC?",
    "Critérios FINER: viável (8 tarefas executadas de forma automatizada em um projeto aberto, dentro de 9 semanas de método e resultados); interessante (responde a uma dúvida atual de empresas que já adotaram IA); original (primeira comparação controlada conhecida do AI-DLC, isolando o processo do modelo); ética (sem participantes externos nem dados pessoais); relevante (relaciona processo, complexidade e custo de retrabalho, com impacto econômico documentado).",
]

HIPOTESE = [
    "Hipótese central: um início de desenvolvimento mais exigente, conduzido pela fase Inception do AI-DLC, reduz a complexidade acidental introduzida no código e, por consequência, o retrabalho necessário para absorver mudanças, diminuindo o lead time total de entrega. Admite-se que o AI-DLC possa ser mais lento na primeira entrega; o ganho esperado está no custo da mudança.",
    "H1 (desfecho principal): o lead time total mediano (entrega inicial + mudança de requisito) é menor com o AI-DLC.",
    "H2 (custo da mudança): o lead time mediano da mudança de requisito (v2) é menor com o AI-DLC.",
    "H3 (mecanismo — retrabalho): o AI-DLC apresenta menos ciclos de correção e menor volume de código reescrito.",
    "H4 (mecanismo — complexidade): o código entregue com o AI-DLC apresenta complexidade ciclomática e cognitiva, medidas por ferramenta independente (SonarQube), igual ou menor.",
    "H5 (não inferioridade de qualidade): o número de defeitos detectados pela suíte de testes oculta e o número de regressões não são maiores com o AI-DLC.",
    "H6 (exploratória): o efeito difere entre desenvolvimento novo e manutenção legada.",
    "As hipóteses serão pré-registradas no repositório antes da coleta, e resultados desfavoráveis serão reportados integralmente.",
]

OBJETIVO_GERAL = [
    "Avaliar experimentalmente se o AI-DLC, aplicado sobre um mesmo assistente de IA, reduz o lead time total, o retrabalho e a complexidade do código em tarefas de desenvolvimento novo e de manutenção legada, sem degradar a qualidade, em comparação com o uso do assistente sem o AI-DLC.",
    "Objetivos específicos:",
    "1. Caracterizar o AI-DLC e sua implementação de referência (awslabs/aidlc-workflows), delimitando as práticas adotadas no experimento às fases Inception e Construction aplicadas à codificação.",
    "2. Construir um catálogo de 8 tarefas (4 novas e 4 legadas), cada uma com uma mudança de requisito posterior e testes de aceitação ocultos definidos antes da execução.",
    "3. Desenvolver um protocolo e um script de execução automatizada que registre tempos, resultados de testes, complexidade e alterações no repositório.",
    "4. Executar cada tarefa nas duas condições, a partir do mesmo commit e com o mesmo modelo.",
    "5. Comparar lead time, retrabalho, complexidade e qualidade entre as condições, separadamente por contexto.",
    "6. Discutir as condições em que o AI-DLC compensa, ou não, o custo de um início mais exigente.",
]

REVISAO = [
    "Complexidade e custo do retrabalho. Brooks (1987) argumenta que não há solução única capaz de eliminar a complexidade essencial do software, mas que a complexidade acidental pode e deve ser reduzida. Ousterhout (2021) a operacionaliza em dependências e obscuridade, que aumentam o esforço de cada mudança. A literatura de economia de software mostra que o custo de correção cresce conforme o defeito avança no ciclo de vida (BOEHM, 1981; BOEHM; BASILI, 2001), e estimativas setoriais quantificam esse efeito: US$ 59,5 bilhões anuais por infraestrutura de testes inadequada nos Estados Unidos, dos quais US$ 22,2 bilhões seriam evitáveis com detecção mais precoce (NIST, 2002), e US$ 2,41 trilhões anuais de custo da baixa qualidade (KRASNER, 2022). Em nível de código, Tornhill e Borg (2022), analisando 39 bases proprietárias, observaram 15 vezes mais defeitos e 124% mais tempo de resolução em código de baixa qualidade.",
    "Velocidade de entrega. Forsgren, Humble e Kim (2018) demonstram que organizações de alto desempenho combinam velocidade e estabilidade, e propõem o lead time de mudanças como uma das métricas centrais de desempenho de entrega, adotadas desde então pelo programa DORA. O relatório DORA (2024) indica que a adoção de IA aumentou a produtividade individual, mas foi acompanhada por redução estimada de throughput e de estabilidade, reforçando que fundamentos como lotes pequenos e testes robustos continuam determinantes.",
    "IA e agentes na Engenharia de Software. Revisões sistemáticas mapeiam o uso de grandes modelos de linguagem em todo o ciclo de desenvolvimento (HOU et al., 2024). Benchmarks como o SWE-bench avaliam a resolução de demandas reais de repositórios abertos com testes ocultos (JIMENEZ et al., 2024), e agentes como o SWE-agent mostram que a interface e o processo em torno do modelo alteram significativamente o desempenho (YANG et al., 2024). Arquiteturas multiagentes com papéis e procedimentos padronizados, como MetaGPT (HONG et al., 2024) e ChatDev (QIAN et al., 2024), sugerem que estruturar o processo reduz erros em cascata. Os estudos de produtividade, contudo, divergem: 55,8% mais rapidez em tarefa isolada (PENG et al., 2023) contra 19% mais lentidão em projetos maduros (BECKER et al., 2025).",
    "AI-DLC. A AWS (2025) apresentou o AI-DLC como metodologia em que a IA conduz o fluxo com supervisão humana: na fase Inception, a intenção de negócio é convertida em requisitos e unidades de trabalho validados pela equipe; na Construction, são propostos arquitetura, modelos de domínio, código e testes; na Operations, a infraestrutura e a implantação. A implementação de referência é aberta (licença MIT-0) e executa sobre diferentes assistentes, incluindo o GitHub Copilot (AWSLABS, 2025), o que permite isolar o efeito do processo mantendo o mesmo modelo.",
    "Método experimental. O desenho segue as diretrizes de experimentação e de pesquisa empírica em Engenharia de Software (WOHLIN et al., 2012; KITCHENHAM et al., 2002) e de relato de experimentos (JEDLITSCHKA; CIOLKOWSKI; PFAHL, 2008), com a tipologia de quase-experimentos de Shadish, Cook e Campbell (2002). As métricas são derivadas dos objetivos pela abordagem GQM (BASILI; CALDIERA; ROMBACH, 1994). A complexidade é medida pela complexidade ciclomática (MCCABE, 1976) e cognitiva (CAMPBELL, 2018). Como os agentes de IA são não determinísticos, a análise segue as recomendações de Arcuri e Briand (2011) para algoritmos aleatorizados, com teste de Wilcoxon (1945) e tamanho de efeito de Cliff (1993), e o protocolo é pré-registrado para evitar decisões analíticas posteriores aos dados (NOSEK et al., 2018).",
    "Lacuna. A literatura sustenta que a complexidade e o retrabalho tardio são caros e que a IA, sozinha, não garante entregas mais rápidas e estáveis; entretanto, não foram localizados estudos controlados que avaliem se um processo de IA com início mais exigente, como o AI-DLC, reduz o custo de mudança. Esta pesquisa busca preencher esse recorte em escala exploratória, seguindo as diretrizes de experimentação em Engenharia de Software de Wohlin et al. (2012).",
]

FORMATO_JUSTIFICATIVA = "Justificativa: a pesquisa cria e avalia, por prototipação e testes, um procedimento prático (o protocolo experimental com o AI-DLC), o que caracteriza pesquisa de desenvolvimento experimental, correspondente ao formato de relatório técnico na Tabela 8 do ebook (AKCIT, 2025). Abordagem mista, com predominância quantitativa; desenho quase-experimental pareado intra-tarefa."

ESCOLHAS_TITULO = "Enquadramento metodológico: para cada dimensão prevista no Regulamento e no ebook (AKCIT, 2025), as opções possíveis e a escolha do grupo."
ESCOLHAS = [
    ("Composição do grupo", "dois ou três discentes (Art. 6º)", "três integrantes",
     "a divisão de papéis permite separar autoria dos testes, execução e revisão cega; o protocolo também é executável por um integrante"),
    ("Tema", "temas das Normas Complementares (Art. 4º)", "Tema 3: Codificação Assistida por IA Generativa",
     "o experimento usa GenAI (GitHub Copilot) para gerar, revisar e refatorar código; o recorte avalia o AI-DLC apenas na codificação assistida, sem implantação (deploy), conforme validado no Gate 1"),
    ("Natureza", "básica ou aplicada", "aplicada",
     "busca resolver um problema prático: o retrabalho e o lead time no desenvolvimento assistido por IA"),
    ("Objetivo", "exploratória, descritiva ou explicativa", "explicativa",
     "investiga o efeito do processo (variável independente) sobre lead time, retrabalho e complexidade (variáveis dependentes); pelo tamanho da amostra, os resultados terão leitura exploratória"),
    ("Procedimento", "bibliográfica, documental, levantamento, campo, quase-experimental, experimental ou pesquisa-ação", "quase-experimental",
     "há manipulação do processo, mas não há randomização de unidades em grupos distintos: cada tarefa é executada nas duas condições e serve de controle de si mesma"),
    ("Abordagem", "quantitativa, qualitativa ou mista", "mista, com predominância quantitativa",
     "métricas numéricas com análise pareada, complementadas pela análise qualitativa das falhas e da revisão cega"),
    ("Método", "pesquisa bibliográfica, pesquisa documental, observacional quantitativa, observacional qualitativa, relato de caso, relato de experiência, benchmarking ou pesquisa de desenvolvimento experimental", "pesquisa de desenvolvimento experimental",
     "cria e avalia, por prototipação e testes, um procedimento prático: o protocolo de desenvolvimento com o AI-DLC"),
    ("Formato", "artigo científico ou relatório técnico (Art. 12)", "relatório técnico",
     "a Tabela 8 do ebook associa a pesquisa de desenvolvimento experimental ao relatório técnico"),
    ("Fonte de dados", "código próprio, código licenciado ou dados públicos", "código aberto licenciado (MIT)",
     "não envolve pessoas nem dados pessoais e dispensa o CEP (Art. 21)"),
]


def escolhas_paragrafos():
    return [ESCOLHAS_TITULO] + [f"{d}: {e} (opções: {o}). Justificativa: {j}." for d, o, e, j in ESCOLHAS]


METODO = [
    "Desenho. Quase-experimento pareado intra-tarefa (cada tarefa é executada nas duas condições) (SHADISH; COOK; CAMPBELL, 2002), planejado e relatado segundo as diretrizes de Wohlin et al. (2012), Kitchenham et al. (2002) e Jedlitschka, Ciolkowski e Pfahl (2008). As métricas foram derivadas dos objetivos pela abordagem GQM (BASILI; CALDIERA; ROMBACH, 1994).",
    "Escopo. Restrito à codificação assistida por IA (Tema 3): das fases do AI-DLC, são aplicadas a Inception e a Construction às tarefas de código; a fase Operations (infraestrutura e implantação) e o deploy ficam fora do escopo.",
    "Projeto experimental. RealWorld “Conduit”, confirmado no Gate 1: aplicação de referência em Node.js/Express (TypeScript e Prisma) de código aberto (licença MIT), que possui especificação OpenAPI oficial e suíte externa de testes de API (GOTHINKSTER, 2024). Por estar sem manutenção ativa desde 2024, oferece código legado real; novas funcionalidades podem ser adicionadas em módulos independentes. O piloto do Stage 2 valida o ambiente e a execução da suíte externa de testes.",
    "Condições. Linha de base: GitHub Copilot em modo agente, como utilizado atualmente pelo grupo. Intervenção: o mesmo GitHub Copilot, mesmo modelo e mesmos parâmetros, com as regras do AI-DLC (awslabs/aidlc-workflows) em versão fixada. Assim, a única variável manipulada é o processo.",
    "Amostra. 8 tarefas pequenas ou médias (4 de desenvolvimento novo e 4 de manutenção legada). Cada tarefa possui duas fases: v1 (requisito inicial) e v2 (mudança de requisito revelada apenas após o aceite da v1, simulando descobertas de pré e pós-implantação). Total: 8 tarefas × 2 condições × 2 fases = 32 execuções, com tempo médio estimado de 30 minutos e máximo de 45 minutos por execução (cerca de 16 horas de execução no total). Trata-se de estudo exploratório, sem pretensão de generalização estatística.",
    "Controle de vieses. Tarefas, mudanças de requisito e testes de aceitação ocultos serão escritos antes da coleta por um integrante que não executa; o protocolo será pré-registrado por commit e tag datados (NOSEK et al., 2018); todas as execuções partirão do mesmo commit; a ordem das condições será alternada entre tarefas; a revisão de qualidade será cega à condição; nenhuma execução será descartada sem registro.",
    "Lead time (definição operacional). Intervalo entre a disponibilização do requisito ao executor e o aceite da entrega (todos os testes ocultos aprovados). Será registrado automaticamente em cada execução, a partir dos timestamps gravados pelo script de execução e pelo log da sessão do agente (início, cada ciclo de correção e aceite) e do histórico do git, separando o tempo de relógio do tempo de intervenção humana.",
    "Métricas. Principal: lead time total (v1 + v2). Secundárias: lead time v1 e v2; retrabalho para absorver a mudança surpresa da v2 (ciclos de correção até o aceite e linhas reescritas, ou churn); complexidade ciclomática (MCCABE, 1976) e cognitiva (CAMPBELL, 2018), calculadas por ferramenta independente (SonarQube), com o lizard como verificação cruzada; qualidade, medida pelo número de defeitos detectados pela suíte de testes oculta e pelas regressões da v1 na v2; intervenções humanas; consumo de tokens, quando disponível.",
    "Análise. Estatística descritiva (mediana, intervalo interquartil), diferença pareada por tarefa, teste de Wilcoxon pareado (WILCOXON, 1945) e tamanho de efeito delta de Cliff (CLIFF, 1993), seguindo as recomendações de Arcuri e Briand (2011) para resultados não determinísticos, apresentados separadamente para desenvolvimento novo e manutenção legada, com gráficos de cada par. A relevância prática será discutida independentemente da significância estatística.",
    "Ameaças à validade e mitigação. Não determinismo do modelo (versão fixada e registro de todas as execuções); aprendizagem do executor (alternância de ordem e de executor); tamanho amostral reduzido (enquadramento exploratório e tamanho de efeito); representatividade do projeto (projeto aberto e auditável, com testes externos).",
    "Papéis. Integrante A: catálogo de tarefas e testes ocultos. Integrante B: revisão cega de qualidade e apoio à análise. Integrante C: script, execuções e consolidação. O protocolo foi desenhado para ser executável por um único integrante, caso necessário, preservando a pré-definição dos testes.",
    "Ética. O estudo utiliza apenas código aberto licenciado, não envolve participantes externos nem dados pessoais e, portanto, não depende de aprovação do Comitê de Ética em Pesquisa (Art. 21 do Regulamento). Credenciais serão protegidas e o uso de IA na pesquisa e na redação será declarado.",
]

REFERENCIAS = [
    'AKCIT. Trabalho de conclusão de curso: método Stage-gate®. Goiânia: AKCIT; CEIA/UFG, 2025.',
    'ARCURI, A.; BRIAND, L. A practical guide for using statistical tests to assess randomized algorithms in software engineering. In: INTERNATIONAL CONFERENCE ON SOFTWARE ENGINEERING (ICSE), 33., 2011, Honolulu. Proceedings [...]. New York: ACM, 2011. p. 1-10. DOI: 10.1145/1985793.1985795.',
    'AWS – AMAZON WEB SERVICES. AI-Driven Development Life Cycle: reimagining software engineering. AWS DevOps & Developer Productivity Blog, 31 jul. 2025. Disponível em: https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/. Acesso em: 6 dez. 2026.',
    'AWSLABS. aidlc-workflows: AI-Driven Life Cycle (AI-DLC) adaptive workflow steering rules for AI coding agents. GitHub, 2025. Disponível em: https://github.com/awslabs/aidlc-workflows. Acesso em: 6 dez. 2026.',
    'BASILI, V. R.; CALDIERA, G.; ROMBACH, H. D. The goal question metric approach. In: MARCINIAK, J. J. (ed.). Encyclopedia of software engineering. New York: John Wiley & Sons, 1994. p. 528-532.',
    'BECKER, J. et al. Measuring the impact of early-2025 AI on experienced open-source developer productivity. arXiv, 2025. arXiv:2507.09089.',
    'BOEHM, B. W. Software engineering economics. Englewood Cliffs: Prentice-Hall, 1981.',
    'BOEHM, B.; BASILI, V. R. Software defect reduction top 10 list. Computer, v. 34, n. 1, p. 135-137, 2001. DOI: 10.1109/2.962984.',
    'BORDENS, K. S.; ABBOTT, B. B. Research design and methods: a process approach. 10. ed. Boston: McGraw-Hill Education, 2018.',
    'BROOKS, F. P. No silver bullet: essence and accidents of software engineering. Computer, v. 20, n. 4, p. 10-19, 1987. DOI: 10.1109/MC.1987.1663532.',
    'CAMPBELL, G. A. Cognitive complexity: an overview and evaluation. In: INTERNATIONAL CONFERENCE ON TECHNICAL DEBT (TechDebt), 2018, Gothenburg. Proceedings [...]. New York: ACM, 2018. p. 57-58. DOI: 10.1145/3194164.3194186.',
    'CLIFF, N. Dominance statistics: ordinal analyses to answer ordinal questions. Psychological Bulletin, v. 114, n. 3, p. 494-509, 1993. DOI: 10.1037/0033-2909.114.3.494.',
    'DORA – DEVOPS RESEARCH AND ASSESSMENT. Accelerate State of DevOps Report 2024. Mountain View: Google Cloud, 2024. Disponível em: https://dora.dev/research/2024/dora-report/. Acesso em: 6 dez. 2026.',
    'FORSGREN, N.; HUMBLE, J.; KIM, G. Accelerate: the science of lean software and DevOps. Portland: IT Revolution, 2018.',
    'GOTHINKSTER. node-express-realworld-example-app. GitHub, 2024. Disponível em: https://github.com/gothinkster/node-express-realworld-example-app. Acesso em: 6 dez. 2026.',
    'HONG, S. et al. MetaGPT: meta programming for a multi-agent collaborative framework. In: INTERNATIONAL CONFERENCE ON LEARNING REPRESENTATIONS (ICLR), 12., 2024. Anais [...]. 2024. arXiv:2308.00352.',
    'HOU, X. et al. Large language models for software engineering: a systematic literature review. ACM Transactions on Software Engineering and Methodology, v. 33, n. 8, 2024. arXiv:2308.10620.',
    'JEDLITSCHKA, A.; CIOLKOWSKI, M.; PFAHL, D. Reporting experiments in software engineering. In: SHULL, F.; SINGER, J.; SJØBERG, D. I. K. (ed.). Guide to advanced empirical software engineering. London: Springer, 2008. p. 201-228. DOI: 10.1007/978-1-84800-044-5_8.',
    'JIMENEZ, C. E. et al. SWE-bench: can language models resolve real-world GitHub issues? In: INTERNATIONAL CONFERENCE ON LEARNING REPRESENTATIONS (ICLR), 12., 2024. Anais [...]. 2024. arXiv:2310.06770.',
    'KITCHENHAM, B. A. et al. Preliminary guidelines for empirical research in software engineering. IEEE Transactions on Software Engineering, v. 28, n. 8, p. 721-734, 2002. DOI: 10.1109/TSE.2002.1027796.',
    'KRASNER, H. The cost of poor software quality in the US: a 2022 report. [S. l.]: Consortium for Information & Software Quality (CISQ), 2022.',
    'MARCONI, M. A.; LAKATOS, E. M. Metodologia do trabalho científico. 9. ed. São Paulo: Atlas, 2021.',
    'MCCABE, T. J. A complexity measure. IEEE Transactions on Software Engineering, v. SE-2, n. 4, p. 308-320, 1976. DOI: 10.1109/TSE.1976.233837.',
    'NIST – NATIONAL INSTITUTE OF STANDARDS AND TECHNOLOGY. The economic impacts of inadequate infrastructure for software testing. Gaithersburg: NIST, 2002. (Planning Report 02-3).',
    'NOSEK, B. A. et al. The preregistration revolution. Proceedings of the National Academy of Sciences, v. 115, n. 11, p. 2600-2606, 2018. DOI: 10.1073/pnas.1708274114.',
    'OUSTERHOUT, J. A philosophy of software design. 2. ed. Palo Alto: Yaknyam Press, 2021.',
    'PENG, S. et al. The impact of AI on developer productivity: evidence from GitHub Copilot. arXiv, 2023. arXiv:2302.06590.',
    'QIAN, C. et al. ChatDev: communicative agents for software development. In: ANNUAL MEETING OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS (ACL), 62., 2024. Anais [...]. 2024. arXiv:2307.07924.',
    'SHADISH, W. R.; COOK, T. D.; CAMPBELL, D. T. Experimental and quasi-experimental designs for generalized causal inference. Boston: Houghton Mifflin, 2002.',
    'STRIPE. The developer coefficient. San Francisco: Stripe, 2018.',
    'TORNHILL, A.; BORG, M. Code Red: the business impact of code quality – a quantitative study of 39 proprietary production codebases. In: INTERNATIONAL CONFERENCE ON TECHNICAL DEBT (TechDebt), 5., 2022. Anais [...]. 2022. arXiv:2203.04374.',
    'WILCOXON, F. Individual comparisons by ranking methods. Biometrics Bulletin, v. 1, n. 6, p. 80-83, 1945. DOI: 10.2307/3001968.',
    'WOHLIN, C. et al. Experimentation in software engineering. Berlin: Springer, 2012.',
    'YANG, J. et al. SWE-agent: agent-computer interfaces enable automated software engineering. In: CONFERENCE ON NEURAL INFORMATION PROCESSING SYSTEMS (NeurIPS), 38., 2024. Anais [...]. 2024. arXiv:2405.15793.',
]

# (stage, [(atividade, semanas)]) — semanas 1..15 da grade do template (recessos excluídos)
CRONOGRAMA = [
    ("Stage 1", [("Proposta e revisão inicial", [1, 2]), ("Gate 1", [3]), ("", [])]),
    ("Stage 2", [("Tarefas, testes ocultos e protocolo", [4, 5]), ("Script e AI-DLC fixado", [5]), ("Piloto e Gate 2", [6])]),
    ("Stage 3", [("Execuções: tarefas novas", [7, 8]), ("Execuções: tarefas legadas", [8, 9]), ("Validação e Gate 3", [9])]),
    ("Stage 4", [("Revisão cega e métricas", [10]), ("Análise estatística", [10, 11]), ("Interpretação e Gate 4", [12])]),
    ("Stage 5", [("Redação (ABNT)", [13, 14]), ("Revisão e Gate 5", [14]), ("", [])]),
    ("Stage 6", [("Slides e resumo", [15]), ("Gate 6: defesa", [15]), ("", [])]),
]

CRONOGRAMA_DATAS = "Semanas: 1–3 = 16/11 a 06/12/2026; 4–5 = 07/12 a 20/12/2026; 6 = 11/01 a 17/01/2027; 7–9 = 18/01 a 05/02/2027; 10–12 = 15/02 a 07/03/2027; 13–14 = 08/03 a 21/03/2027; 15 = 22/03 a 04/04/2027. Recessos (21/12 a 10/01 e Carnaval) excluídos."


def _nota(quem, tempo, objetivo, fala, transicao=""):
    texto = f"QUEM APRESENTA: {quem} | TEMPO: {tempo}\nOBJETIVO DO SLIDE: {objetivo}\n\nSUGESTÃO DE FALA (adapte com suas palavras; não leia):\n{fala}"
    if transicao:
        texto += f"\n\nTRANSIÇÃO: {transicao}"
    return texto


NOTAS_SLIDES = [
    _nota("Rodrigo", "30 s", "apresentar o grupo, o tema e a ideia central em uma frase.",
          "“Olá, professor. Eu sou o Rodrigo, e estes são o Daniel e o Rafael. Nosso TCC está no Tema 3, Codificação Assistida por Inteligência Artificial Generativa. O título é ‘Menos complexidade, menos retrabalho’. Em uma frase: queremos medir, com um experimento controlado, se começar o desenvolvimento com IA de forma mais exigente, usando o AI-DLC da AWS, evita retrabalho no final. O formato é relatório técnico.”",
          "“Começo pelo problema que motivou a pesquisa.”"),
    _nota("Rodrigo", "1 min 30 s", "mostrar que a complexidade tem custo econômico e deixar claro que a tese ampla é contexto, não o que será testado.",
          "“Brooks, em 1987, separou dois tipos de complexidade: a essencial, que vem do problema, e a acidental, que vem da forma como construímos a solução. A acidental pode ser reduzida. Ousterhout, de Stanford, define complexidade como tudo o que torna um sistema difícil de entender e de mudar.\n"
          "Essa complexidade custa caro. O CISQ estima que a baixa qualidade de software custa pelo menos 2,41 trilhões de dólares por ano só nos Estados Unidos. Tornhill e Borg mostraram que código de baixa qualidade tem 15 vezes mais defeitos e leva 124% mais tempo para resolver problemas. A Stripe aponta que o desenvolvedor gasta 17,3 das 41,1 horas semanais com manutenção e código ruim. E Boehm e Basili relatam que corrigir um defeito depois da entrega pode custar até 100 vezes mais do que corrigi-lo em requisitos e projeto.\n"
          "Nossa tese ampla é que ignorar a complexidade no início gera refações antes e depois do deploy, e isso pesa na velocidade das organizações. Ela é grande demais para um TCC; por isso, aqui ela é contexto, e não o que vamos testar.”",
          "“E a IA entra exatamente nesse ponto. Daniel.”"),
    _nota("Daniel", "1 min", "mostrar que a evidência sobre IA é divergente e motivar o foco no processo, e não no modelo.",
          "“A pergunta é: a IA acelera o código, mas acelera a entrega? As evidências divergem. Peng e colegas, em 2023, mediram que desenvolvedores com Copilot terminaram uma tarefa isolada 55,8% mais rápido. Mas o estudo do METR, de 2025, viu desenvolvedores experientes ficarem 19% mais lentos em repositórios reais e maduros. E o relatório DORA 2024, do Google, associou mais adoção de IA a uma queda estimada de 1,5% no throughput e de 7,2% na estabilidade das entregas.\n"
          "Uma explicação plausível é que a IA, sem processo, acelera também a produção de complexidade acidental, e o custo aparece depois, como retrabalho. Por isso olhamos para o processo, e não para o modelo.”",
          "“Um processo que se propõe a resolver isso é o AI-DLC.”"),
    _nota("Daniel", "1 min", "explicar o AI-DLC e apontar a lacuna de pesquisa.",
          "“O AI-DLC, AI-Driven Development Life Cycle, foi publicado pela AWS em 2025. A ideia central é: a IA conduz e o humano valida. São três fases. Na Inception, a intenção vira requisitos e unidades de trabalho, com perguntas da IA e validação humana, o que a AWS chama de Mob Elaboration. Na Construction, vêm arquitetura, código e testes em ciclos curtos, chamados Bolts. Na Operations, a implantação, com supervisão humana.\n"
          "O ponto importante para nós: a AWS liberou uma implementação aberta, com licença MIT-0, que roda dentro do GitHub Copilot. Isso permite manter o mesmo assistente e o mesmo modelo e mudar só o processo. E não encontramos uma avaliação controlada e independente do AI-DLC, principalmente sobre o custo de mudanças. Essa é a lacuna.”",
          "“Daí vem a nossa pergunta. Rafael.”"),
    _nota("Rafael", "1 min 30 s", "apresentar a pergunta de pesquisa e as hipóteses, admitindo que a v1 pode ser mais lenta.",
          "“Nossa pergunta é: com o mesmo assistente de IA, o AI-DLC reduz o lead time total, incluindo uma mudança de requisito posterior, o retrabalho e a complexidade do código, sem piorar a qualidade?\n"
          "São seis hipóteses. A principal é a H1: o lead time total, somando a versão inicial e a mudança, será menor com o AI-DLC. A H2 olha só a mudança, a v2. A H3 mede o retrabalho: ciclos de correção e código reescrito. A H4 mede complexidade ciclomática e cognitiva. A H5 é de não inferioridade: a qualidade, medida por testes ocultos e regressões, não pode piorar. A H6 é exploratória: verifica se o efeito muda entre código novo e legado.\n"
          "Um ponto honesto: admitimos que o AI-DLC pode ser mais lento na v1, porque exige mais no início. A aposta está na v2 e no total. A cadeia que vamos observar é processo, complexidade, retrabalho e lead time.”",
          "“Antes do desenho, mostramos como nos enquadramos nas opções do Regulamento. Daniel.”"),
    _nota("Daniel", "45 s", "mostrar, para cada opção da documentação, a escolha do grupo e o porquê.",
          "“Esta tabela mostra, para cada opção que o Regulamento e o ebook permitem, o que escolhemos. Tema 3, Codificação Assistida por IA Generativa. Pesquisa aplicada, explicativa, quase-experimental e com abordagem mista, predominantemente quantitativa. O método é pesquisa de desenvolvimento experimental e, por isso, o formato é relatório técnico, como indica a Tabela 8 do ebook. É quase-experimental porque não sorteamos grupos: cada tarefa roda nas duas condições e é controle de si mesma. E usamos código aberto com licença MIT, sem pessoas nem dados pessoais; portanto, não dependemos do CEP.”",
          "“O Rodrigo explica o desenho.”"),
    _nota("Rodrigo", "1 min 30 s", "mostrar que só o processo muda e explicar a mudança surpresa (v2).",
          "“O princípio do desenho é: só o processo muda. No controle, usamos o GitHub Copilot em modo agente, como usamos hoje. Na intervenção, o mesmo Copilot, com o mesmo modelo, mais as regras do AI-DLC numa versão fixada.\n"
          "Cada tarefa parte do mesmo commit nas duas condições. Primeiro vem a v1, o requisito inicial, aceita por testes ocultos. Depois do aceite, chega uma mudança surpresa, a v2, que simula o que se descobre perto do deploy ou depois dele. Ela precisa passar nos testes sem causar regressão. Tempo, testes, churn e complexidade são coletados automaticamente.\n"
          "O projeto proposto é o RealWorld Conduit, um clone do Medium em Node e Express, com licença MIT, especificação OpenAPI e suíte de testes externa; vamos confirmá-lo no piloto. São 8 tarefas, 4 novas e 4 legadas, vezes 2 condições, vezes 2 fases: 32 execuções. É um estudo exploratório.”",
          "“O Rafael mostra por que o resultado será confiável.”"),
    _nota("Rafael", "1 min", "antecipar as críticas da banca e mostrar como cada uma é tratada.",
          "“Cada item aqui responde a uma crítica previsível. Os testes ocultos são escritos antes, por quem não executa: o aceite é automático, sem opinião. O protocolo é pré-registrado num commit datado antes da coleta, então não dá para mudar o critério depois de ver o resultado. Mesmo modelo e mesmo commit isolam o processo. A ordem das condições é alternada, para reduzir o efeito de aprendizagem. A revisão de qualidade é cega. E a análise é pareada: mediana, intervalo interquartil, teste de Wilcoxon e tamanho de efeito. Se o resultado for nulo ou negativo, ele também será reportado.”",
          "“O Daniel fala de ética, papéis e riscos.”"),
    _nota("Daniel", "1 min", "mostrar que o trabalho não depende de CEP, que os papéis são claros e que os riscos têm mitigação.",
          "“Na ética: usamos só código aberto licenciado, sem participantes externos nem dados pessoais. Por isso, pelo Art. 21, não precisamos do CEP. O uso de IA será declarado no relatório.\n"
          "Nos papéis: A escreve as tarefas e os testes ocultos; B faz a revisão cega e a análise; C cuida do script, das execuções e da consolidação. O protocolo também foi pensado para ser executável por uma pessoa, se necessário.\n"
          "Nos riscos: o não determinismo da IA é tratado com versão fixada e registro de todas as execuções; a amostra pequena, com leitura exploratória e tamanho de efeito; e a representatividade, com um projeto aberto, auditável e com testes externos.”",
          "“O Rafael mostra o cronograma.”"),
    _nota("Rafael", "45 s", "mostrar que o cronograma cabe nos stages e onde fica a coleta.",
          "“O cronograma segue os seis stages do TCC. No Stage 2, nas semanas 4 a 6, escrevemos as tarefas, os testes ocultos e o protocolo, fixamos a versão do AI-DLC e fazemos o piloto antes do Gate 2. A coleta das 32 execuções acontece nas semanas 7 a 9, no Stage 3. Depois vêm a revisão cega e a análise estatística no Stage 4, a redação do relatório técnico no Stage 5 e a defesa no Stage 6. Os recessos já foram descontados.”",
          "“O Rodrigo fecha.”"),
    _nota("Rodrigo", "1 min", "fechar com a contribuição e pedir feedback objetivo ao avaliador.",
          "“Para fechar, esperamos três contribuições. A primeira é a primeira comparação controlada que conhecemos do AI-DLC, separando o efeito do processo do efeito do modelo. A segunda é evidência sobre quando um início mais exigente compensa o custo, ou quando não compensa. A terceira é um protocolo com scripts reprodutíveis, abertos no repositório.\n"
          "Os próximos passos, no Stage 2, são confirmar o projeto no piloto, escrever as 8 tarefas com as mudanças e os testes ocultos, pré-registrar o protocolo e rodar o piloto. Professor, gostaríamos do seu retorno principalmente sobre três pontos: o projeto escolhido, o tamanho da amostra e as métricas. Obrigado.”"),
]
