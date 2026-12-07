"""Gera a versão Markdown da proposta do Stage 1 a partir do mesmo conteúdo do DOCX."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import conteudo_stage1 as c  # noqa: E402

SAIDA = Path(__file__).resolve().parent.parent / Path("docs/tcc/12-proposta-stage-1-v2.md")


def secao(titulo, paragrafos):
    return [f"## {titulo}", ""] + [x for p in paragrafos for x in (p, "")]


linhas = [f"# Stage 1 — Proposta de pesquisa (v2)", "", f"**Título provisório:** {c.TITULO}", "",
          "**Integrantes:** " + "; ".join(c.INTEGRANTES), ""]
linhas += secao("1. Tema", c.TEMA)
linhas += secao("2. Problema e pergunta de pesquisa", c.PROBLEMA)
linhas += secao("3. Hipóteses", c.HIPOTESE)
linhas += secao("4. Objetivos", c.OBJETIVO_GERAL)
linhas += secao("5. Revisão bibliográfica inicial", c.REVISAO)
linhas += secao("6. Formato", ["Relatório técnico — pesquisa de desenvolvimento experimental.", c.FORMATO_JUSTIFICATIVA])
linhas += ["## 7. Método preliminar", "", c.ESCOLHAS_TITULO, "", "| Dimensão | Opções da documentação | Escolha do grupo | Justificativa |", "|---|---|---|---|"]
linhas += [f"| {d} | {o} | **{e}** | {j} |" for d, o, e, j in c.ESCOLHAS] + [""]
linhas += [x for p in c.METODO for x in (p, "")]
linhas += ["## 8. Cronograma", "", "| Stage | Atividade | Semanas |", "|---|---|---|"]
for stage, atividades in c.CRONOGRAMA:
    for atividade, semanas in atividades:
        if atividade:
            linhas.append(f"| {stage} | {atividade} | {', '.join(map(str, semanas))} |")
linhas += ["", c.CRONOGRAMA_DATAS, ""]
linhas += secao("Referências", c.REFERENCIAS)
SAIDA.write_text("\n".join(linhas).rstrip() + "\n", encoding="utf-8")
print("ok", SAIDA)
