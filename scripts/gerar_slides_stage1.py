"""Gera os slides da apresentação do Gate 1 (cerca de 10 minutos)."""
import sys
from pathlib import Path

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_TICK_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

sys.path.insert(0, str(Path(__file__).parent))
import conteudo_stage1 as c  # noqa: E402

SAIDA = Path(__file__).resolve().parent.parent / Path("docs/apresentacao/gate-1-ideacao.pptx")
ROXO = RGBColor(0x50, 0x4E, 0xE5)
ESCURO = RGBColor(0x1F, 0x1F, 0x3A)
CINZA = RGBColor(0x5A, 0x5A, 0x6E)
CLARO = RGBColor(0xEE, 0xEB, 0xFF)
BRANCO = RGBColor(0xFF, 0xFF, 0xFF)

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
VAZIO = prs.slide_layouts[6]


def caixa(slide, x, y, w, h, texto="", tam=18, cor=ESCURO, negrito=False, fundo=None, alinhar=PP_ALIGN.LEFT):
    if fundo is not None:
        shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
        shp.fill.solid()
        shp.fill.fore_color.rgb = fundo
        shp.line.fill.background()
        shp.adjustments[0] = 0.08
    else:
        shp = slide.shapes.add_textbox(x, y, w, h)
    tf = shp.text_frame
    tf.word_wrap = True
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, m, Inches(0.15))
    linhas = texto if isinstance(texto, list) else [texto]
    for i, ln in enumerate(linhas):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = alinhar
        p.space_after = Pt(6)
        bold = negrito
        if isinstance(ln, tuple):
            ln, bold = ln
        r = p.add_run()
        r.text = ln
        r.font.size = Pt(tam)
        r.font.bold = bold
        r.font.color.rgb = cor
        r.font.name = "Arial"
    return shp


def slide_base(titulo, numero, notas=""):
    s = prs.slides.add_slide(VAZIO)
    barra = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.12))
    barra.fill.solid()
    barra.fill.fore_color.rgb = ROXO
    barra.line.fill.background()
    caixa(s, Inches(0.6), Inches(0.35), Inches(12), Inches(0.9), titulo, 30, ESCURO, True)
    caixa(s, Inches(0.6), Inches(6.95), Inches(9), Inches(0.4), "Gate 1 — Ideação | Especialização em Engenharia de Software (AKCIT/UFG)", 11, CINZA)
    caixa(s, Inches(12.0), Inches(6.95), Inches(0.9), Inches(0.4), str(numero), 11, CINZA, alinhar=PP_ALIGN.RIGHT)
    if notas:
        s.notes_slide.notes_text_frame.text = notas
    return s


# 1. Capa
s = prs.slides.add_slide(VAZIO)
fundo = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
fundo.fill.solid()
fundo.fill.fore_color.rgb = ESCURO
fundo.line.fill.background()
caixa(s, Inches(0.8), Inches(1.4), Inches(11.5), Inches(0.6), "TCC — GATE 1: IDEAÇÃO", 16, RGBColor(0xB9, 0xB5, 0xFF), True)
caixa(s, Inches(0.8), Inches(2.0), Inches(11.5), Inches(1.0), "Menos complexidade, menos retrabalho", 40, BRANCO, True)
caixa(s, Inches(0.8), Inches(3.2), Inches(11.5), Inches(1.2), "Avaliação experimental do AI-DLC em desenvolvimento novo e manutenção legada assistidos por IA", 24, BRANCO)
caixa(s, Inches(0.8), Inches(4.9), Inches(11.5), Inches(1.4), [", ".join(c.INTEGRANTES), "Especialização em Engenharia de Software: Automação e Inovação com IA Generativa — AKCIT/UFG", "Formato: relatório técnico (pesquisa de desenvolvimento experimental)"], 15, RGBColor(0xD8, 0xD6, 0xF5))
s.notes_slide.notes_text_frame.text = "Rodrigo (30 s): apresentar o grupo e o título. Uma frase: queremos medir se um início mais exigente com IA evita retrabalho no fim."

# 2. Problema
s = slide_base("O problema: complexidade ignorada vira retrabalho", 2,
               "Rodrigo (1 min 30 s): tese ampla (Brooks, Ousterhout). Mostrar que o custo é econômico, citando as fontes. Deixar claro que a tese ampla é contexto, não o que vamos testar.")
cards = [
    ("US$ 2,41 tri/ano", "custo da baixa qualidade de software nos EUA (KRASNER, 2022)"),
    ("15x mais defeitos", "e 124% mais tempo de resolução em código de baixa qualidade (TORNHILL; BORG, 2022)"),
    ("17,3 de 41,1 h", "semanais do desenvolvedor gastas com manutenção e código ruim (STRIPE, 2018)"),
    ("até 100x", "mais caro corrigir após a entrega do que em requisitos e projeto (BOEHM; BASILI, 2001)"),
]
for i, (num, desc) in enumerate(cards):
    x = Inches(0.6 + i * 3.07)
    caixa(s, x, Inches(1.5), Inches(2.9), Inches(2.6), [(num, True), desc], 15, ESCURO, fundo=CLARO)
    s.shapes[-1].text_frame.paragraphs[0].runs[0].font.size = Pt(26)
    s.shapes[-1].text_frame.paragraphs[0].runs[0].font.color.rgb = ROXO
caixa(s, Inches(0.6), Inches(4.5), Inches(12), Inches(2.2), [
    "Brooks (1987): complexidade essencial vs. acidental — a acidental pode ser reduzida.",
    "Ousterhout (2021): complexidade é tudo o que torna o sistema difícil de entender e de mudar.",
    ("Tese ampla (contexto, não testada): ignorar a complexidade no início gera refações antes e depois do deploy, e isso pesa na velocidade das organizações.", True),
], 17)

# 3. IA: evidência divergente
s = slide_base("A IA acelera o código, mas acelera a entrega?", 3,
               "Daniel (1 min): evidência divergente. Hipótese explicativa: IA sem processo também acelera a produção de complexidade acidental.")
cd = CategoryChartData()
cd.categories = ["Peng et al. (2023)\ntarefa isolada", "Becker et al. (2025)\nprojetos maduros", "DORA (2024)\nthroughput", "DORA (2024)\nestabilidade"]
cd.add_series("Variação (%)", (55.8, -19.0, -1.5, -7.2))
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.6), Inches(1.4), Inches(7.2), Inches(5.2), cd)
ch = gf.chart
ch.has_legend = False
ch.has_title = False
ch.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW
ch.plots[0].has_data_labels = True
ch.plots[0].data_labels.font.size = Pt(14)
ch.plots[0].data_labels.number_format = '+0.0"%";-0.0"%"'
ch.plots[0].data_labels.number_format_is_linked = False
ch.category_axis.tick_labels.font.size = Pt(12)
ch.value_axis.tick_labels.font.size = Pt(11)
ser = ch.plots[0].series[0]
ser.invert_if_negative = False
for idx, v in enumerate((55.8, -19.0, -1.5, -7.2)):
    pt = ser.points[idx]
    pt.format.fill.solid()
    pt.format.fill.fore_color.rgb = ROXO if v > 0 else RGBColor(0xE0, 0x5A, 0x5A)
caixa(s, Inches(8.1), Inches(1.5), Inches(4.7), Inches(5), [
    ("Leitura", True),
    "+55,8% de velocidade em tarefa isolada com Copilot.",
    "−19% para devs experientes em repositórios reais.",
    "Mais adoção de IA ↔ menos throughput e estabilidade.",
    ("Explicação plausível: IA sem processo acelera também a complexidade acidental e empurra o custo para o retrabalho.", True),
], 16, fundo=CLARO)

# 4. AI-DLC
s = slide_base("A proposta da AWS: AI-DLC", 4,
               "Daniel (1 min): IA conduz, humano valida. Implementação aberta (MIT-0) roda no GitHub Copilot, o que permite isolar o processo do modelo. Não há avaliação empírica independente localizada: essa é a lacuna.")
fases = [("Inception", "Intenção → requisitos e unidades de trabalho, com perguntas e validação humana (Mob Elaboration)"),
         ("Construction", "Arquitetura, domínio, código e testes em ciclos curtos (Bolts / Mob Construction)"),
         ("Operations", "Infraestrutura e implantação com supervisão humana")]
for i, (f, d) in enumerate(fases):
    x = Inches(0.6 + i * 4.1)
    caixa(s, x, Inches(1.5), Inches(3.8), Inches(0.8), f, 24, BRANCO, True, fundo=ROXO, alinhar=PP_ALIGN.CENTER)
    caixa(s, x, Inches(2.4), Inches(3.8), Inches(1.9), d, 16, ESCURO, fundo=CLARO)
caixa(s, Inches(0.6), Inches(4.6), Inches(12), Inches(2.1), [
    "Fonte: AWS (2025); implementação de referência awslabs/aidlc-workflows (MIT-0), compatível com GitHub Copilot, Claude Code, Kiro, Cursor e outros.",
    ("Lacuna: não localizamos avaliação controlada e independente do AI-DLC — em especial sobre o custo de mudanças.", True),
], 17)

# 5. Pergunta e hipóteses
s = slide_base("Pergunta de pesquisa e hipóteses", 5,
               "Rafael (1 min 30 s): ler a pergunta. Destacar que admitimos o AI-DLC mais lento na v1; a aposta está na v2 e no total.")
caixa(s, Inches(0.6), Inches(1.35), Inches(12.1), Inches(1.5),
      "Com o mesmo assistente de IA, o AI-DLC reduz o lead time total — incluindo uma mudança de requisito posterior —, o retrabalho e a complexidade do código, sem degradar a qualidade?",
      19, ESCURO, True, fundo=CLARO)
hs = [("H1", "Lead time total (v1 + v2) menor"), ("H2", "Lead time da mudança (v2) menor"), ("H3", "Menos ciclos de correção e código reescrito"),
      ("H4", "Complexidade ciclomática/cognitiva igual ou menor"), ("H5", "Qualidade não inferior (testes ocultos, regressões)"), ("H6", "Efeito novo vs. legado (exploratória)")]
for i, (h, d) in enumerate(hs):
    col, lin = i % 3, i // 3
    x, y = Inches(0.6 + col * 4.1), Inches(3.1 + lin * 1.6)
    caixa(s, x, y, Inches(3.9), Inches(1.4), [(h, True), d], 16, ESCURO, fundo=CLARO if h != "H1" else RGBColor(0xD9, 0xD5, 0xFF))
caixa(s, Inches(0.6), Inches(6.35), Inches(12), Inches(0.5), "Cadeia observada: processo → complexidade → retrabalho → lead time", 15, ROXO, True)

# 6. Enquadramento
s = slide_base("Opções da documentação × escolha do grupo", 6,
               "Daniel (45 s): para cada dimensão do Regulamento e do ebook, mostrar a escolha e o porquê. Destaque: desenvolvimento experimental → relatório técnico (Tabela 8); quase-experimental porque cada tarefa é seu próprio controle, sem randomização em grupos.")
tab = s.shapes.add_table(len(c.ESCOLHAS) + 1, 3, Inches(0.6), Inches(1.35), Inches(12.1), Inches(5.4)).table
for j, (cab, larg) in enumerate([("Dimensão", 2.1), ("Opções da documentação", 5.6), ("Escolha do grupo", 4.4)]):
    tab.columns[j].width = Inches(larg)
    tab.cell(0, j).text = cab
for i, (d, o, e, _j) in enumerate(c.ESCOLHAS, start=1):
    for j, txt in enumerate((d, o, e)):
        tab.cell(i, j).text = txt
for i in range(len(c.ESCOLHAS) + 1):
    for j in range(3):
        cel = tab.cell(i, j)
        cel.margin_top = cel.margin_bottom = Inches(0.03)
        cel.vertical_anchor = MSO_ANCHOR.MIDDLE
        for p in cel.text_frame.paragraphs:
            for r in p.runs:
                r.font.size = Pt(12)
                r.font.name = "Arial"
                r.font.bold = i == 0 or j == 2
                r.font.color.rgb = BRANCO if i == 0 else ESCURO
        cel.fill.solid()
        cel.fill.fore_color.rgb = ROXO if i == 0 else (CLARO if j == 2 else BRANCO)

# 7. Desenho experimental
s = slide_base("Desenho: só o processo muda", 7,
               "Rodrigo (1 min 30 s): mesma tarefa, mesmo commit, mesmo modelo. v2 é a mudança surpresa revelada depois do aceite da v1. 32 execuções curtas, automatizadas.")
caixa(s, Inches(0.6), Inches(1.4), Inches(5.9), Inches(1.9), [("Controle", True), "GitHub Copilot (modo agente), como usado hoje"], 18, ESCURO, fundo=CLARO)
caixa(s, Inches(6.8), Inches(1.4), Inches(5.9), Inches(1.9), [("Intervenção", True), "Mesmo Copilot + mesmo modelo + regras do AI-DLC (versão fixada)"], 18, BRANCO, fundo=ROXO)
etapas = ["Mesmo commit inicial", "v1: requisito inicial → aceite por testes ocultos", "v2: mudança surpresa → aceite + sem regressão", "Métricas automáticas: tempo, testes, churn, complexidade"]
for i, e in enumerate(etapas):
    x = Inches(0.6 + i * 3.07)
    caixa(s, x, Inches(3.65), Inches(2.85), Inches(1.5), e, 15, ESCURO, fundo=CLARO, alinhar=PP_ALIGN.CENTER)
caixa(s, Inches(0.6), Inches(5.4), Inches(12), Inches(1.4), [
    ("Projeto: RealWorld “Conduit” (Node/Express, MIT) — especificação OpenAPI e suíte de testes externa; legado real desde 2024.", False),
    ("Amostra: 8 tarefas (4 novas + 4 legadas) × 2 condições × 2 fases = 32 execuções — estudo exploratório.", True),
], 16)

# 8. Rigor
s = slide_base("Por que o resultado será confiável", 8,
               "Rafael (1 min): cada item fecha uma crítica previsível da banca. Resultado nulo ou negativo também será reportado.")
itens = [("Testes ocultos escritos antes", "por quem não executa: aceite é automático, sem opinião"),
         ("Protocolo pré-registrado", "commit datado com hipóteses, tarefas, métricas e análise antes da coleta"),
         ("Mesmo modelo, mesmo commit", "isola o efeito do processo"),
         ("Ordem alternada", "reduz efeito de aprendizagem"),
         ("Revisão cega de qualidade", "revisor não sabe a condição"),
         ("Análise pareada", "mediana, IQR, Wilcoxon e tamanho de efeito, por contexto")]
for i, (t, d) in enumerate(itens):
    col, lin = i % 2, i // 2
    caixa(s, Inches(0.6 + col * 6.1), Inches(1.4 + lin * 1.75), Inches(5.9), Inches(1.55), [(t, True), d], 17, ESCURO, fundo=CLARO)

# 9. Ética, papéis e riscos
s = slide_base("Ética, papéis e riscos", 9,
               "Daniel (1 min): sem CEP (Art. 21). Papéis claros; o protocolo é executável por uma pessoa, se necessário.")
caixa(s, Inches(0.6), Inches(1.4), Inches(3.9), Inches(5.2), [("Ética", True), "Só código aberto licenciado.", "Sem participantes externos nem dados pessoais → sem CEP (Art. 21).", "Uso de IA declarado."], 16, fundo=CLARO)
caixa(s, Inches(4.7), Inches(1.4), Inches(3.9), Inches(5.2), [("Papéis", True), "A: tarefas e testes ocultos.", "B: revisão cega e análise.", "C: script, execuções e consolidação.", "Plano B: executável por um integrante."], 16, fundo=CLARO)
caixa(s, Inches(8.8), Inches(1.4), Inches(3.9), Inches(5.2), [("Riscos → mitigação", True), "Não determinismo → versão fixada, todas as execuções registradas.", "Amostra pequena → exploratório + tamanho de efeito.", "Projeto pouco representativo → aberto, auditável, com testes externos."], 16, fundo=CLARO)

# 10. Cronograma
s = slide_base("Cronograma (Stage-gate)", 10,
               "Rafael (45 s): Gate 2 com protocolo pré-registrado e piloto. Coleta nas semanas 7–9.")
rows, cols = 7, 16
tbl = s.shapes.add_table(rows, cols, Inches(0.6), Inches(1.4), Inches(12.1), Inches(4.4)).table
tbl.columns[0].width = Inches(4.0)
for j in range(1, cols):
    tbl.columns[j].width = Inches(8.1 / 15)
hdr = ["Stage / atividades principais"] + [str(i) for i in range(1, 16)]
for j, h in enumerate(hdr):
    cel = tbl.cell(0, j)
    cel.text = h
    cel.fill.solid()
    cel.fill.fore_color.rgb = ESCURO
    for p in cel.text_frame.paragraphs:
        for r in p.runs:
            r.font.size, r.font.bold, r.font.color.rgb = Pt(12), True, BRANCO
for i, (stage, atividades) in enumerate(c.CRONOGRAMA, start=1):
    semanas = sorted({w for _, ws in atividades for w in ws})
    nomes = [a for a, _ in atividades if a]
    cel = tbl.cell(i, 0)
    cel.text = f"{stage}: " + "; ".join(nomes)
    for p in cel.text_frame.paragraphs:
        for r in p.runs:
            r.font.size = Pt(10)
    for j in range(1, cols):
        cj = tbl.cell(i, j)
        cj.text = ""
        cj.fill.solid()
        cj.fill.fore_color.rgb = ROXO if j in semanas else RGBColor(0xF5, 0xF5, 0xFA)
caixa(s, Inches(0.6), Inches(6.0), Inches(12), Inches(0.8), c.CRONOGRAMA_DATAS, 11, CINZA)

# 11. Encerramento
s = slide_base("Contribuição esperada e próximos passos", 11,
               "Rodrigo (1 min): fechar com a contribuição e pedir feedback do orientador sobre projeto, tamanho da amostra e métricas.")
caixa(s, Inches(0.6), Inches(1.4), Inches(6), Inches(5.2), [("Contribuição", True),
      "Primeira comparação controlada conhecida do AI-DLC, isolando processo de modelo.",
      "Evidência sobre quando um início mais exigente compensa o custo — ou não.",
      "Protocolo e scripts reprodutíveis, abertos no repositório."], 17, fundo=CLARO)
caixa(s, Inches(6.8), Inches(1.4), Inches(5.9), Inches(5.2), [("Próximos passos (Stage 2)", True),
      "Confirmar o projeto experimental no piloto.",
      "Escrever as 8 tarefas, mudanças e testes ocultos.",
      "Pré-registrar o protocolo (commit datado).",
      "Script de execução e piloto.",
      ("Pedido ao orientador: validar o projeto, a amostra e as métricas.", True)], 17, fundo=CLARO)

SAIDA.parent.mkdir(parents=True, exist_ok=True)
prs.save(SAIDA)
print("ok", SAIDA)
