# Guia de leitura das referências do TCC

São as 34 referências da proposta (24 do Gate 1 e 10 de método incluídas após o Gate 1, a pedido da orientadora) (`scripts/conteudo_stage1.py`), organizadas por papel no argumento. Cada item informa onde ler, o que a fonte sustenta no TCC e os números citados.

**Prioridade:** ★★★ ler antes do Gate 1 · ★★ ler no Stage 2 · ★ consulta pontual.

**Ordem sugerida para quem tem pouco tempo (cerca de 4 h):** AWS (2025) → Brooks (1987) → DORA (2024, seção de IA) → Peng et al. (2023) → Becker et al. / METR (2025) → Tornhill & Borg (2022) → Krasner / CISQ (2022, sumário executivo) → Wohlin et al. (2012, capítulos de planejamento do experimento).

---

## Bloco A — O objeto: AI-DLC

### AWS (2025) — AI-Driven Development Life Cycle ★★★
- **Onde ler:** https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/ (aberto, cerca de 15 min).
- **O que sustenta:** definição oficial do AI-DLC, as fases Inception, Construction e Operations, Mob Elaboration, Units of Work e Bolts, e o papel humano de validar planos.
- **Atenção:** é texto de fornecedor. No TCC, use como descrição do método, não como evidência de eficácia.

### AWSLABS (2025) — aidlc-workflows ★★★
- **Onde ler:** https://github.com/awslabs/aidlc-workflows (README e pasta de regras).
- **O que sustenta:** a implementação de referência (licença MIT-0) que será usada no experimento, com suporte a GitHub Copilot. Fixar a versão no protocolo do Stage 2.

## Bloco B — A tese: complexidade, qualidade e retrabalho

### Brooks (1987) — No silver bullet ★★★
- **Onde ler:** DOI 10.1109/MC.1987.1663532 (IEEE Computer; cópias circulam livremente pelo título).
- **O que sustenta:** a distinção entre complexidade **essencial** e **acidental**. É a base conceitual da hipótese: o AI-DLC atacaria a complexidade acidental introduzida por decisões apressadas.

### Ousterhout (2021) — A philosophy of software design ★★
- **Onde ler:** livro (2ª ed.). Comece pelos capítulos iniciais, sobre a natureza da complexidade e "programação estratégica vs. tática".
- **O que sustenta:** a definição operacional de complexidade (o que torna o sistema difícil de entender e modificar) e o argumento de que investir em design no início reduz o custo das mudanças. Casa diretamente com a fase v2 do experimento.

### Boehm (1981) — Software engineering economics ★
- **Onde ler:** livro clássico; consulta pontual.
- **O que sustenta:** origem da curva de custo de corrigir defeitos em fases tardias.

### Boehm & Basili (2001) — Software defect reduction top 10 list ★★
- **Onde ler:** DOI 10.1109/2.962984 (3 páginas).
- **O que sustenta:** a relação de custo crescente para corrigir defeitos tarde, popularizada como "regra de 10".
- **Atenção:** não atribuir a regra a Myers como fato confirmado (ver `docs/tcc/11-referencia-regra-10-myers.md`).

## Bloco C — O custo financeiro (números confirmados)

### Krasner / CISQ (2022) — The cost of poor software quality in the US ★★★
- **Onde ler:** site do CISQ (it-cisq.org), relatório de 2022; leia o sumário executivo.
- **Números citados:** custo da baixa qualidade de software nos EUA de pelo menos **US$ 2,41 trilhões/ano**; dívida técnica acumulada de cerca de **US$ 1,52 trilhão**.

### Stripe (2018) — The developer coefficient ★★
- **Onde ler:** relatório da Stripe (PDF curto).
- **Números citados:** **17,3 h** de **41,1 h** semanais gastas com manutenção e código ruim; custo de oportunidade de cerca de **US$ 85 bilhões/ano**.
- **Atenção:** é pesquisa de opinião com desenvolvedores e executivos, não medição direta. Declarar isso no texto.

### Tornhill & Borg (2022) — Code Red ★★★
- **Onde ler:** https://arxiv.org/abs/2203.04374 (aberto).
- **Números citados:** código de baixa qualidade tem **15x mais defeitos**, **124% mais tempo** de resolução e ciclos máximos até **9x maiores** (39 bases de código proprietárias).
- **O que sustenta:** é a evidência empírica mais direta de que qualidade do código afeta velocidade de entrega.

### NIST (2002) — The economic impacts of inadequate infrastructure for software testing ★
- **Onde ler:** Planning Report 02-3, no site do NIST.
- **Números citados:** **US$ 59,5 bilhões/ano** em custos por testes inadequados nos EUA; **US$ 22,2 bilhões** evitáveis.
- **Atenção:** dado antigo; usar como série histórica, ao lado do CISQ 2022.

## Bloco D — Velocidade de entrega e IA

### Forsgren, Humble & Kim (2018) — Accelerate ★★
- **Onde ler:** livro; parte I (resultados) basta.
- **O que sustenta:** lead time for changes como métrica de desempenho de entrega e a comparação entre organizações de alto e baixo desempenho. É o enquadramento usado no lugar de citar empresas pelo nome.

### DORA (2024) — Accelerate State of DevOps Report 2024 ★★★
- **Onde ler:** https://dora.dev/research/2024/dora-report/ (gratuito); foque no capítulo sobre IA.
- **Números citados:** maior adoção de IA associada a cerca de **−1,5% de throughput** e **−7,2% de estabilidade** de entrega.
- **O que sustenta:** IA sem processo não garante entrega mais rápida, justificando testar um processo (AI-DLC) e não só a ferramenta.

### Peng et al. (2023) — The impact of AI on developer productivity ★★★
- **Onde ler:** https://arxiv.org/abs/2302.06590 (curto).
- **Número citado:** com Copilot, a tarefa isolada foi concluída **55,8% mais rápido**.
- **O que sustenta:** o lado otimista da literatura; tarefa pequena, nova e isolada.

### Becker et al. / METR (2025) — Measuring the impact of early-2025 AI ★★★
- **Onde ler:** https://arxiv.org/abs/2507.09089.
- **Número citado:** desenvolvedores experientes ficaram **19% mais lentos** em projetos reais e maduros.
- **O que sustenta:** o contraste com Peng et al. mostra que o contexto (projeto real, legado) muda o resultado. Por isso o TCC separa desenvolvimento novo de manutenção legada.

## Bloco E — Estado da arte em agentes de IA para engenharia de software

### Hou et al. (2024) — LLMs for software engineering: a systematic literature review ★★
- **Onde ler:** https://arxiv.org/abs/2308.10620 (longo; leia introdução, taxonomia e conclusões).
- **O que sustenta:** panorama da área e lacuna: poucos estudos avaliam processos de desenvolvimento, e não só modelos.

### Jimenez et al. (2024) — SWE-bench ★★
- **Onde ler:** https://arxiv.org/abs/2310.06770.
- **O que sustenta:** avaliar agentes com issues reais e testes ocultos de aceitação, a mesma lógica dos testes ocultos do experimento.

### Yang et al. (2024) — SWE-agent ★
- **Onde ler:** https://arxiv.org/abs/2405.15793.
- **O que sustenta:** a interface entre agente e repositório muda o desempenho; reforça a necessidade de fixar ferramenta e modelo.

### Hong et al. (2024) — MetaGPT ★
- **Onde ler:** https://arxiv.org/abs/2308.00352.
- **O que sustenta:** papéis e procedimentos padronizados (SOPs) entre agentes; antecedente acadêmico de processos estruturados como o AI-DLC.

### Qian et al. (2024) — ChatDev ★
- **Onde ler:** https://arxiv.org/abs/2307.07924.
- **O que sustenta:** desenvolvimento por agentes organizados em fases, como um ciclo de vida em cascata; outro antecedente do AI-DLC.

## Bloco F — Método científico e institucional

### Wohlin et al. (2012) — Experimentation in software engineering ★★★
- **Onde ler:** livro (Springer). Capítulos sobre escopo, planejamento, ameaças à validade e análise.
- **O que sustenta:** desenho do experimento, hipóteses, emparelhamento e ameaças à validade. É a referência que a banca espera ver no método.

### Bordens & Abbott (2018) — Research design and methods ★
- **O que sustenta:** desenho intra-sujeitos, contrabalanceamento e controle de variáveis.

### Marconi & Lakatos (2021) — Metodologia do trabalho científico ★
- **O que sustenta:** referência nacional para classificação da pesquisa e normalização.

### AKCIT (2025) — Trabalho de conclusão de curso: método Stage-gate® ★★★
- **Onde ler:** `docs/akcit/02-ebook-tcc-08-08-2025-doi.md` neste repositório.
- **O que sustenta:** formato relatório técnico para pesquisa de desenvolvimento experimental (Tabela 8) e as regras dos gates.

### Gothinkster (2024) — node-express-realworld-example-app ★★
- **Onde ler:** https://github.com/gothinkster/node-express-realworld-example-app (licença MIT).
- **O que sustenta:** o projeto do experimento, confirmado no Gate 1. A especificação e as suítes de teste ficam em https://github.com/gothinkster/realworld.

## Bloco G — Desenho metodológico (incluído após o Gate 1)

### Kitchenham et al. (2002) — Preliminary guidelines for empirical research in software engineering ★★★
- **Onde ler:** IEEE TSE 28(8), p. 721-734. DOI: https://doi.org/10.1109/TSE.2002.1027796.
- **O que sustenta:** diretrizes de contexto, desenho, coleta, análise e relato que o protocolo segue.

### Jedlitschka, Ciolkowski & Pfahl (2008) — Reporting experiments in software engineering ★★
- **Onde ler:** capítulo em *Guide to advanced empirical software engineering* (Springer). DOI: https://doi.org/10.1007/978-1-84800-044-5_8.
- **O que sustenta:** a estrutura do relatório final do experimento (Stage 5).

### Shadish, Cook & Campbell (2002) — Experimental and quasi-experimental designs ★★
- **Onde ler:** livro (Houghton Mifflin). Capítulos sobre validade e desenhos quase-experimentais.
- **O que sustenta:** a classificação do desenho como quase-experimental e as ameaças à validade.

### Basili, Caldiera & Rombach (1994) — The goal question metric approach ★★
- **Onde ler:** verbete da *Encyclopedia of software engineering* (Wiley), p. 528-532.
- **O que sustenta:** a derivação das métricas a partir das perguntas e hipóteses (GQM).

### McCabe (1976) — A complexity measure ★★
- **Onde ler:** IEEE TSE SE-2(4), p. 308-320. DOI: https://doi.org/10.1109/TSE.1976.233837.
- **O que sustenta:** a definição da complexidade ciclomática medida pelo SonarQube.

### Campbell (2018) — Cognitive complexity: an overview and evaluation ★★
- **Onde ler:** TechDebt 2018 (ACM), p. 57-58. DOI: https://doi.org/10.1145/3194164.3194186.
- **O que sustenta:** a definição da complexidade cognitiva, métrica do SonarQube criada pela SonarSource.

### Arcuri & Briand (2011) — Statistical tests for randomized algorithms in SE ★★★
- **Onde ler:** ICSE 2011 (ACM), p. 1-10. DOI: https://doi.org/10.1145/1985793.1985795.
- **O que sustenta:** como analisar resultados não determinísticos (o agente de IA), com testes não paramétricos e tamanho de efeito.

### Wilcoxon (1945) — Individual comparisons by ranking methods ★
- **Onde ler:** Biometrics Bulletin 1(6), p. 80-83. DOI: https://doi.org/10.2307/3001968.
- **O que sustenta:** o teste pareado não paramétrico da análise.

### Cliff (1993) — Dominance statistics ★
- **Onde ler:** Psychological Bulletin 114(3), p. 494-509. DOI: https://doi.org/10.1037/0033-2909.114.3.494.
- **O que sustenta:** o tamanho de efeito (delta de Cliff), adequado a amostras pequenas e ordinais.

### Nosek et al. (2018) — The preregistration revolution ★★
- **Onde ler:** PNAS 115(11), p. 2600-2606. DOI: https://doi.org/10.1073/pnas.1708274114.
- **O que sustenta:** o pré-registro do protocolo (tag `pre-registro-v1`) contra decisões analíticas posteriores aos dados.

---

## Como dividir a leitura no grupo

| Integrante | Blocos | Para preparar |
|---|---|---|
| A | A, F e G | Perguntas da banca sobre o método e o AI-DLC |
| B | D e E | Perguntas sobre IA, produtividade e estado da arte |
| C | B e C | Abertura da apresentação: tese da complexidade e números financeiros |
