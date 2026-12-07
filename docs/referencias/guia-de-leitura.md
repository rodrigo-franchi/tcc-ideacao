# Guia de leitura das referências do TCC

São as 24 referências da proposta do Stage 1 (`scripts/conteudo_stage1.py`), organizadas por papel no argumento. Cada item informa onde ler, o que a fonte sustenta no TCC e os números citados.

**Prioridade:** ★★★ ler antes do Gate 1 · ★★ ler no Stage 2 · ★ consulta pontual.

**Ordem sugerida para quem tem pouco tempo (cerca de 4 h):** 2 → 8 → 9 (seção de IA) → 19 → 4 → 22 → 15 (sumário executivo) → 23 (capítulos de planejamento do experimento).

---

## Bloco A — O objeto: AI-DLC

### 2. AWS (2025) — AI-Driven Development Life Cycle ★★★
- **Onde ler:** https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/ (aberto, cerca de 15 min).
- **O que sustenta:** definição oficial do AI-DLC, as fases Inception, Construction e Operations, Mob Elaboration, Units of Work e Bolts, e o papel humano de validar planos.
- **Atenção:** é texto de fornecedor. No TCC, use como descrição do método, não como evidência de eficácia.

### 3. AWSLABS (2025) — aidlc-workflows ★★★
- **Onde ler:** https://github.com/awslabs/aidlc-workflows (README e pasta de regras).
- **O que sustenta:** a implementação de referência (licença MIT-0) que será usada no experimento, com suporte a GitHub Copilot. Fixar a versão no protocolo do Stage 2.

## Bloco B — A tese: complexidade, qualidade e retrabalho

### 8. Brooks (1987) — No silver bullet ★★★
- **Onde ler:** DOI 10.1109/MC.1987.1663532 (IEEE Computer; cópias circulam livremente pelo título).
- **O que sustenta:** a distinção entre complexidade **essencial** e **acidental**. É a base conceitual da hipótese: o AI-DLC atacaria a complexidade acidental introduzida por decisões apressadas.

### 18. Ousterhout (2021) — A philosophy of software design ★★
- **Onde ler:** livro (2ª ed.). Comece pelos capítulos iniciais, sobre a natureza da complexidade e "programação estratégica vs. tática".
- **O que sustenta:** a definição operacional de complexidade (o que torna o sistema difícil de entender e modificar) e o argumento de que investir em design no início reduz o custo das mudanças. Casa diretamente com a fase v2 do experimento.

### 5. Boehm (1981) — Software engineering economics ★
- **Onde ler:** livro clássico; consulta pontual.
- **O que sustenta:** origem da curva de custo de corrigir defeitos em fases tardias.

### 6. Boehm & Basili (2001) — Software defect reduction top 10 list ★★
- **Onde ler:** DOI 10.1109/2.962984 (3 páginas).
- **O que sustenta:** a relação de custo crescente para corrigir defeitos tarde, popularizada como "regra de 10".
- **Atenção:** não atribuir a regra a Myers como fato confirmado (ver `docs/tcc/11-referencia-regra-10-myers.md`).

## Bloco C — O custo financeiro (números confirmados)

### 15. Krasner / CISQ (2022) — The cost of poor software quality in the US ★★★
- **Onde ler:** site do CISQ (it-cisq.org), relatório de 2022; leia o sumário executivo.
- **Números citados:** custo da baixa qualidade de software nos EUA de pelo menos **US$ 2,41 trilhões/ano**; dívida técnica acumulada de cerca de **US$ 1,52 trilhão**.

### 21. Stripe (2018) — The developer coefficient ★★
- **Onde ler:** relatório da Stripe (PDF curto).
- **Números citados:** **17,3 h** de **41,1 h** semanais gastas com manutenção e código ruim; custo de oportunidade de cerca de **US$ 85 bilhões/ano**.
- **Atenção:** é pesquisa de opinião com desenvolvedores e executivos, não medição direta. Declarar isso no texto.

### 22. Tornhill & Borg (2022) — Code Red ★★★
- **Onde ler:** https://arxiv.org/abs/2203.04374 (aberto).
- **Números citados:** código de baixa qualidade tem **15x mais defeitos**, **124% mais tempo** de resolução e ciclos máximos até **9x maiores** (39 bases de código proprietárias).
- **O que sustenta:** é a evidência empírica mais direta de que qualidade do código afeta velocidade de entrega.

### 17. NIST (2002) — The economic impacts of inadequate infrastructure for software testing ★
- **Onde ler:** Planning Report 02-3, no site do NIST.
- **Números citados:** **US$ 59,5 bilhões/ano** em custos por testes inadequados nos EUA; **US$ 22,2 bilhões** evitáveis.
- **Atenção:** dado antigo; usar como série histórica, ao lado do CISQ 2022.

## Bloco D — Velocidade de entrega e IA

### 10. Forsgren, Humble & Kim (2018) — Accelerate ★★
- **Onde ler:** livro; parte I (resultados) basta.
- **O que sustenta:** lead time for changes como métrica de desempenho de entrega e a comparação entre organizações de alto e baixo desempenho. É o enquadramento usado no lugar de citar empresas pelo nome.

### 9. DORA (2024) — Accelerate State of DevOps Report 2024 ★★★
- **Onde ler:** https://dora.dev/research/2024/dora-report/ (gratuito); foque no capítulo sobre IA.
- **Números citados:** maior adoção de IA associada a cerca de **−1,5% de throughput** e **−7,2% de estabilidade** de entrega.
- **O que sustenta:** IA sem processo não garante entrega mais rápida, justificando testar um processo (AI-DLC) e não só a ferramenta.

### 19. Peng et al. (2023) — The impact of AI on developer productivity ★★★
- **Onde ler:** https://arxiv.org/abs/2302.06590 (curto).
- **Número citado:** com Copilot, a tarefa isolada foi concluída **55,8% mais rápido**.
- **O que sustenta:** o lado otimista da literatura; tarefa pequena, nova e isolada.

### 4. Becker et al. / METR (2025) — Measuring the impact of early-2025 AI ★★★
- **Onde ler:** https://arxiv.org/abs/2507.09089.
- **Número citado:** desenvolvedores experientes ficaram **19% mais lentos** em projetos reais e maduros.
- **O que sustenta:** o contraste com Peng et al. mostra que o contexto (projeto real, legado) muda o resultado. Por isso o TCC separa desenvolvimento novo de manutenção legada.

## Bloco E — Estado da arte em agentes de IA para engenharia de software

### 13. Hou et al. (2024) — LLMs for software engineering: a systematic literature review ★★
- **Onde ler:** https://arxiv.org/abs/2308.10620 (longo; leia introdução, taxonomia e conclusões).
- **O que sustenta:** panorama da área e lacuna: poucos estudos avaliam processos de desenvolvimento, e não só modelos.

### 14. Jimenez et al. (2024) — SWE-bench ★★
- **Onde ler:** https://arxiv.org/abs/2310.06770.
- **O que sustenta:** avaliar agentes com issues reais e testes ocultos de aceitação, a mesma lógica dos testes ocultos do experimento.

### 24. Yang et al. (2024) — SWE-agent ★
- **Onde ler:** https://arxiv.org/abs/2405.15793.
- **O que sustenta:** a interface entre agente e repositório muda o desempenho; reforça a necessidade de fixar ferramenta e modelo.

### 12. Hong et al. (2024) — MetaGPT ★
- **Onde ler:** https://arxiv.org/abs/2308.00352.
- **O que sustenta:** papéis e procedimentos padronizados (SOPs) entre agentes; antecedente acadêmico de processos estruturados como o AI-DLC.

### 20. Qian et al. (2024) — ChatDev ★
- **Onde ler:** https://arxiv.org/abs/2307.07924.
- **O que sustenta:** desenvolvimento por agentes organizados em fases, como um ciclo de vida em cascata; outro antecedente do AI-DLC.

## Bloco F — Método científico e institucional

### 23. Wohlin et al. (2012) — Experimentation in software engineering ★★★
- **Onde ler:** livro (Springer). Capítulos sobre escopo, planejamento, ameaças à validade e análise.
- **O que sustenta:** desenho do experimento, hipóteses, emparelhamento e ameaças à validade. É a referência que a banca espera ver no método.

### 7. Bordens & Abbott (2018) — Research design and methods ★
- **O que sustenta:** desenho intra-sujeitos, contrabalanceamento e controle de variáveis.

### 16. Marconi & Lakatos (2021) — Metodologia do trabalho científico ★
- **O que sustenta:** referência nacional para classificação da pesquisa e normalização.

### 1. AKCIT (2025) — Trabalho de conclusão de curso: método Stage-gate® ★★★
- **Onde ler:** `docs/akcit/02-ebook-tcc-08-08-2025-doi.md` neste repositório.
- **O que sustenta:** formato relatório técnico para pesquisa de desenvolvimento experimental (Tabela 8) e as regras dos gates.

### 11. Gothinkster (2024) — node-express-realworld-example-app ★★
- **Onde ler:** https://github.com/gothinkster/node-express-realworld-example-app (licença MIT).
- **O que sustenta:** o projeto do experimento, provisório até o piloto do Stage 2. A especificação e as suítes de teste ficam em https://github.com/gothinkster/realworld.

---

## Como dividir a leitura no grupo

| Integrante | Blocos | Para preparar |
|---|---|---|
| A | A e F | Perguntas da banca sobre o método e o AI-DLC |
| B | D e E | Perguntas sobre IA, produtividade e estado da arte |
| C | B e C | Abertura da apresentação: tese da complexidade e números financeiros |
