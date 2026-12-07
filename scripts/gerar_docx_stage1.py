"""Gera o DOCX limpo do Stage 1 a partir do template preenchido, removendo duplicações."""
import copy
import re
import sys
from pathlib import Path

import docx
from docx.oxml.ns import qn
from docx.shared import Cm

sys.path.insert(0, str(Path(__file__).parent))
import conteudo_stage1 as c  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
ORIG = RAIZ / Path("docs/tcc/05-stage-1-proposta-pesquisa.docx")
SAIDA = RAIZ / Path("docs/tcc/05-stage-1-proposta-pesquisa-v2.docx")
W = qn


def limpar_pergunta(tc, novo_texto=None):
    """Mantém só o texto da pergunta no 1º parágrafo (remove a resposta colada após <w:br>)."""
    p = tc.findall(f".//{W('w:p')}")[0]
    primeiro_t = None
    corte = False
    for r in p.findall(W("w:r")):
        for ch in list(r):
            if ch.tag == W("w:rPr"):
                continue
            if corte or (ch.tag == W("w:br") and primeiro_t is not None):
                corte = True
                r.remove(ch)
            elif ch.tag == W("w:t") and primeiro_t is None:
                primeiro_t = ch
        if corte and not [x for x in r if x.tag != W("w:rPr")]:
            p.remove(r)
    if novo_texto is not None and primeiro_t is not None:
        primeiro_t.text = novo_texto


def novo_paragrafo(texto, negrito_prefixo=None, recuo=False):
    p = docx.oxml.OxmlElement("w:p")
    ppr = docx.oxml.OxmlElement("w:pPr")
    sp = docx.oxml.OxmlElement("w:spacing")
    sp.set(W("w:before"), "0")
    sp.set(W("w:after"), "100")
    sp.set(W("w:line"), "276")
    sp.set(W("w:lineRule"), "auto")
    ppr.append(sp)
    if recuo:
        ind = docx.oxml.OxmlElement("w:ind")
        ind.set(W("w:left"), "284")
        ppr.append(ind)
    jc = docx.oxml.OxmlElement("w:jc")
    jc.set(W("w:val"), "both")
    ppr.append(jc)
    p.append(ppr)

    def run(txt, bold=False):
        r = docx.oxml.OxmlElement("w:r")
        rpr = docx.oxml.OxmlElement("w:rPr")
        f = docx.oxml.OxmlElement("w:rFonts")
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            f.set(W(a), "Arial")
        rpr.append(f)
        if bold:
            rpr.append(docx.oxml.OxmlElement("w:b"))
        for tag in ("w:sz", "w:szCs"):
            s = docx.oxml.OxmlElement(tag)
            s.set(W("w:val"), "20")
            rpr.append(s)
        r.append(rpr)
        t = docx.oxml.OxmlElement("w:t")
        t.set(qn("xml:space"), "preserve")
        t.text = txt
        r.append(t)
        p.append(r)

    if negrito_prefixo and texto.startswith(negrito_prefixo):
        run(negrito_prefixo, bold=True)
        run(texto[len(negrito_prefixo):])
    else:
        run(texto)
    return p


def prefixo(texto):
    for sep in (". ", ": "):
        i = texto.find(sep)
        if 0 < i < 45:
            return texto[: i + 1]
    return None


def preencher(tc, paragrafos, destacar=True, recuar_numerados=False):
    for p in tc.findall(W("w:p")):
        tc.remove(p)
    for txt in paragrafos:
        num = recuar_numerados and txt[:2].rstrip(".").isdigit()
        tc.append(novo_paragrafo(txt, prefixo(txt) if destacar else None, recuo=num))


def sombrear(tc, cor):
    tcpr = tc.find(W("w:tcPr"))
    if tcpr is None:
        tcpr = docx.oxml.OxmlElement("w:tcPr")
        tc.insert(0, tcpr)
    shd = tcpr.find(W("w:shd"))
    if shd is None:
        shd = docx.oxml.OxmlElement("w:shd")
        tcpr.append(shd)
    shd.set(W("w:val"), "clear")
    shd.set(W("w:color"), "auto")
    shd.set(W("w:fill"), cor)


def texto_celula(tc, texto, tamanho="14"):
    ps = tc.findall(W("w:p"))
    for p in ps[1:]:
        tc.remove(p)
    p = ps[0] if ps else tc.append(docx.oxml.OxmlElement("w:p"))
    for r in p.findall(W("w:r")):
        p.remove(r)
    novo = novo_paragrafo(texto)
    for r in novo.findall(W("w:r")):
        r.find(W("w:rPr")).find(W("w:sz")).set(W("w:val"), tamanho)
        r.find(W("w:rPr")).find(W("w:szCs")).set(W("w:val"), tamanho)
        p.append(r)
    jc = p.find(f"{W('w:pPr')}/{W('w:jc')}")
    if jc is not None:
        jc.set(W("w:val"), "left")


def ajustar_pagina(d):
    """Fixa o papel timbrado à página e afasta o texto dos logos (topo) e das ondas (rodapé)."""
    sec = d.sections[0]
    sec.top_margin, sec.bottom_margin = Cm(3.6), Cm(2.8)
    sec.header_distance, sec.footer_distance = Cm(1.0), Cm(2.0)
    for shape in sec.header._element.iter("{urn:schemas-microsoft-com:vml}shape"):
        estilo = shape.get("style")
        estilo = re.sub(r"mso-position-(horizontal|vertical)-relative:[a-z-]+", r"mso-position-\1-relative:page", estilo)
        estilo = re.sub(r"margin-left:[-0-9.]+pt", "margin-left:0pt", estilo)
        estilo = re.sub(r"margin-top:[-0-9.]+pt", "margin-top:0pt", estilo)
        shape.set("style", estilo)


def cronograma_em_nova_pagina(tbl, primeira_linha):
    novo = docx.oxml.OxmlElement("w:tbl")
    for tag in ("w:tblPr", "w:tblGrid"):
        novo.append(copy.deepcopy(tbl.find(W(tag))))
    for tr in tbl.findall(W("w:tr"))[primeira_linha:]:
        novo.append(tr)
    quebra = docx.oxml.OxmlElement("w:p")
    r = docx.oxml.OxmlElement("w:r")
    br = docx.oxml.OxmlElement("w:br")
    br.set(W("w:type"), "page")
    r.append(br)
    quebra.append(r)
    tbl.addnext(quebra)
    quebra.addnext(novo)


def main():

    d = docx.Document(ORIG)
    rows = d.tables[0]._tbl.tr_lst
    tc = lambda i, j=0: rows[i].findall(W("w:tc"))[j]

    for i in (0, 2, 6, 8, 10, 12, 14, 16):
        limpar_pergunta(tc(i))
    limpar_pergunta(tc(4), "Qual é a hipótese da pesquisa?")

    preencher(tc(1), [f"Título provisório: {c.TITULO}"] + c.TEMA)
    preencher(tc(3), c.PROBLEMA)
    preencher(tc(5), c.HIPOTESE)
    preencher(tc(7), c.OBJETIVO_GERAL, destacar=False, recuar_numerados=True)
    preencher(tc(9), c.REVISAO)
    tc(11, 1).append(novo_paragrafo(c.FORMATO_JUSTIFICATIVA, "Justificativa:"))
    preencher(tc(13), c.escolhas_paragrafos() + c.METODO)
    preencher(tc(15), c.REFERENCIAS, destacar=False)

    grade = rows[17].find(f".//{W('w:tbl')}")
    linhas = grade.findall(W("w:tr"))
    idx = 1
    for _stage, atividades in c.CRONOGRAMA:
        idx += 1  # linha do rótulo do stage
        for atividade, semanas in atividades:
            cels = linhas[idx].findall(W("w:tc"))
            texto_celula(cels[0], atividade)
            for s in semanas:
                sombrear(cels[s], "804EE5")
            idx += 1
    nota = novo_paragrafo(c.CRONOGRAMA_DATAS)
    rows[17].findall(W("w:tc"))[0].append(nota)
    cronograma_em_nova_pagina(d.tables[0]._tbl, 16)

    corpo = list(d.element.body.iterchildren())
    subtitulo = corpo[2].findall(W("w:r"))
    for r in subtitulo:
        t = r.find(W("w:t"))
        if t is not None and t.text == "SUBTÍTULO":
            t.text = ""
    nomes = corpo[4].findall(W("w:r"))
    for r in nomes[1:]:
        corpo[4].remove(r)
    for p, nome in zip(corpo[5:8], c.INTEGRANTES):
        for r in p.findall(W("w:r")):
            p.remove(r)
        r = docx.oxml.OxmlElement("w:r")
        rpr = copy.deepcopy(nomes[0].find(W("w:rPr")))
        if rpr is not None:
            for b in rpr.findall(W("w:b")) + rpr.findall(W("w:bCs")):
                rpr.remove(b)
            r.append(rpr)
        t = docx.oxml.OxmlElement("w:t")
        t.text = nome
        r.append(t)
        p.append(r)
    sobra = [el for el in corpo[-4:-1] if el.tag == W("w:p") and not "".join(el.itertext()).strip()]
    for el in sobra[1:]:
        d.element.body.remove(el)
    if sobra:
        final = sobra[0]
        ppr = final.find(W("w:pPr"))
        if ppr is None:
            ppr = docx.oxml.OxmlElement("w:pPr")
            final.insert(0, ppr)
        for antigo in ppr.findall(W("w:spacing")):
            ppr.remove(antigo)
        sp = docx.oxml.OxmlElement("w:spacing")
        sp.set(W("w:before"), "0")
        sp.set(W("w:after"), "0")
        sp.set(W("w:line"), "20")
        sp.set(W("w:lineRule"), "exact")
        posteriores = {W(f"w:{t}") for t in ("ind", "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc",
                                              "textDirection", "textAlignment", "textboxTightWrap", "outlineLvl",
                                              "divId", "cnfStyle", "rPr", "sectPr", "pPrChange")}
        seguinte = next((el for el in ppr if el.tag in posteriores), None)
        if seguinte is None:
            ppr.append(sp)
        else:
            seguinte.addprevious(sp)

    ajustar_pagina(d)
    d.core_properties.title = c.TITULO
    d.core_properties.author = "; ".join(c.INTEGRANTES)
    d.save(SAIDA)
    print("ok", SAIDA)


if __name__ == "__main__":
    main()
