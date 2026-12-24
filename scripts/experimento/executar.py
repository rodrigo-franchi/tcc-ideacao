"""Orquestra uma execução do experimento: branch, eventos com horário, avaliação oculta, regressão, churn e complexidade.

Uso (ver docs/protocolo/execucao.md):
  executar.py linha-base
  executar.py iniciar --tarefa N1 --condicao aidlc --fase v1 --executor C
  executar.py intervencao --id N1-aidlc-v1 --tipo inicio|fim --nota "..."
  executar.py esclarecer --id N1-aidlc-v1
  executar.py pergunta --id N1-aidlc-v1 --lacuna N1-LAC01|fora --texto "..."
  executar.py avaliar --id N1-aidlc-v1
  executar.py finalizar --id N1-aidlc-v1 [--tokens 12345]
  executar.py anonimizar
"""
import argparse
import csv
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from base64 import b64encode
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CONDUIT = Path(os.environ.get("CONDUIT_DIR", RAIZ.parent / "exp" / "conduit-api"))
OCULTOS = Path(os.environ.get("TESTES_OCULTOS", RAIZ.parent / "exp" / "testes-ocultos"))
OCULTOS_REPO = os.environ.get("TESTES_OCULTOS_REPO")
AIDLC_RUNTIME = Path(os.environ.get("AIDLC_RUNTIME", RAIZ.parent / "exp" / "aidlc-runtime" / "runtime" / "copilot"))
POSTMAN = Path(os.environ.get("POSTMAN_COLLECTION", RAIZ.parent / "exp" / "postman-2024" / "Conduit.postman_collection.json"))
RESULTADOS = Path(os.environ.get("RESULTADOS", RAIZ / "resultados"))
HURL = os.environ.get("HURL_BIN", "hurl")
COMMIT_BASE = "30b68e1e881462b2f4164ea09ab4c4f5699c7b0b"
TIMEBOX_MIN = 45
HOST = "http://localhost:3000"
NODE_IMG = "node:20-bookworm"
NEWMAN_IMG = "postman/newman:6-alpine"
DB_ENV = {"DATABASE_URL": "postgresql://postgres:conduit@localhost:5432/conduit", "JWT_SECRET": "dev-only"}
EXCLUIR_CHURN = [".aidlc", ".github", "aidlc", "aidlc-docs", ".vscode", "AGENTS.md", ".gitignore",
                 "package-lock.json", "src/prisma/migrations"]
CAMPOS_CSV = ["id", "tarefa", "tipo", "condicao", "fase", "executor", "inicio", "fim", "lead_time_min",
              "timebox_estourado", "tempo_humano_min", "ciclos", "defeitos_ocultos", "asserts_ocultos",
              "lacunas_total", "lacunas_aprovadas", "perguntas", "lacunas_perguntadas",
              "regressoes", "churn_adicionadas", "churn_removidas", "churn_linhas", "arquivos_alterados",
              "lizard_ccn_total", "lizard_funcoes", "sonar_complexity", "sonar_cognitive_complexity",
              "sonar_ncloc", "tokens", "commit_final"]


def agora():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sh(cmd, cwd=None, check=True, env=None, capture=True):
    r = subprocess.run(cmd, cwd=cwd, env={**os.environ, **(env or {})}, text=True,
                       stdout=subprocess.PIPE if capture else None, stderr=subprocess.STDOUT if capture else None)
    if check and r.returncode != 0:
        sys.exit(f"falhou: {' '.join(map(str, cmd))}\n{r.stdout or ''}")
    return r


def git(*args, check=True):
    return sh(["git", "-C", str(CONDUIT), *args], check=check).stdout.strip()


def pasta(id_):
    return RESULTADOS / "execucoes" / id_


def evento(id_, nome, **dados):
    with (pasta(id_) / "eventos.jsonl").open("a") as f:
        f.write(json.dumps({"ts": agora(), "evento": nome, **dados}, ensure_ascii=False) + "\n")


def eventos(id_):
    return [json.loads(l) for l in (pasta(id_) / "eventos.jsonl").read_text().splitlines() if l.strip()]


def estado(id_):
    return json.loads((pasta(id_) / "estado.json").read_text())


def minutos(a, b):
    return round((datetime.fromisoformat(b) - datetime.fromisoformat(a)).total_seconds() / 60, 2)


def subir_api():
    sh(["docker", "rm", "-f", "conduit-api"], check=False)
    env_args = [a for k in DB_ENV for a in ("-e", k)]
    preparo = sh(["docker", "run", "--rm", "--network", "host", "-v", f"{CONDUIT}:/app", "-w", "/app", *env_args,
                  NODE_IMG, "bash", "-c",
                  "npm ci --no-audit --no-fund && npx prisma generate && npx prisma migrate reset --force --skip-seed"],
                 env=DB_ENV, check=False)
    if preparo.returncode != 0:
        return False, preparo.stdout[-2000:]
    sh(["docker", "run", "-d", "--name", "conduit-api", "--network", "host", "-v", f"{CONDUIT}:/app", "-w", "/app",
        *env_args, "-e", "NODE_ENV=development", "-e", "PORT=3000", NODE_IMG, "npx", "nx", "serve", "api"], env=DB_ENV)
    for _ in range(90):
        try:
            urllib.request.urlopen(f"{HOST}/api/tags", timeout=2)
            return True, ""
        except Exception:
            time.sleep(2)
    return False, sh(["docker", "logs", "--tail", "50", "conduit-api"], check=False).stdout


def rodar_hurl(arquivos, relatorio):
    """Retorna {criterio: [asserts_total, asserts_falhos]}; o critério é o nome do arquivo .hurl."""
    if not arquivos:
        return {}
    relatorio.mkdir(parents=True, exist_ok=True)
    sh([HURL, "--test", "--jobs", "1", "--variable", f"host={HOST}", "--variable", f"uid={int(time.time())}", "--report-json", str(relatorio),
        *map(str, arquivos)], check=False)
    resultado = {}
    for item in json.loads((relatorio / "report.json").read_text()):
        total = falhos = 0
        for entrada in item.get("entries", []):
            for a in entrada.get("asserts", []):
                total += 1
                falhos += 0 if a.get("success") else 1
        if not item.get("success") and falhos == 0:
            falhos = 1
        resultado[Path(item["filename"]).stem] = [total, falhos]
    return resultado


def rodar_postman(relatorio):
    """Retorna o conjunto de asserções Postman reprovadas (requisição::asserção)."""
    relatorio.parent.mkdir(parents=True, exist_ok=True)
    sh(["docker", "run", "--rm", "--network", "host", "-v", f"{POSTMAN.parent}:/col:ro", "-v",
        f"{relatorio.parent}:/out", NEWMAN_IMG, "run", f"/col/{POSTMAN.name}", "--delay-request", "50",
        "--global-var", f"APIURL={HOST}/api", "--global-var", "USERNAME=regressao", "--global-var",
        "EMAIL=regressao@example.com", "--global-var", "PASSWORD=regressao", "--reporters", "json",
        "--reporter-json-export", f"/out/{relatorio.name}"], check=False)
    dados = json.loads(relatorio.read_text())
    falhas = {f"{f['source']['name']}::{f['error'].get('test', f['error'].get('message', ''))}"
              for f in dados["run"]["failures"]}
    return falhas, dados["run"]["stats"]["assertions"]["total"]


def medir_lizard():
    saida = sh([sys.executable, "-m", "lizard", "-l", "typescript", "--csv", "-x", "*/migrations/*", "-x",
                "*/node_modules/*", str(CONDUIT / "src")], check=False).stdout
    linhas = [l for l in csv.reader(saida.splitlines()) if len(l) > 1 and l[1].isdigit()]
    return sum(int(l[1]) for l in linhas), len(linhas)


def medir_sonar(chave):
    url, token = os.environ.get("SONAR_HOST_URL"), os.environ.get("SONAR_TOKEN")
    if not (url and token):
        return {}
    sh(["docker", "run", "--rm", "--network", "host", "-e", f"SONAR_HOST_URL={url}", "-e", "SONAR_TOKEN",
        "-v", f"{CONDUIT}:/usr/src", "sonarsource/sonar-scanner-cli:11",
        f"-Dsonar.projectKey={chave}", "-Dsonar.sources=src", "-Dsonar.qualitygate.wait=false",
        "-Dsonar.exclusions=**/migrations/**,**/tests/**,**/*.test.ts,**/node_modules/**", "-Dsonar.scm.disabled=true"],
       env={"SONAR_TOKEN": token})
    auth = {"Authorization": "Basic " + b64encode(f"{token}:".encode()).decode()}

    def get(caminho):
        return json.load(urllib.request.urlopen(urllib.request.Request(url + caminho, headers=auth)))

    for _ in range(60):
        fila = get(f"/api/ce/component?component={chave}")
        if not fila.get("queue") and fila.get("current", {}).get("status") in ("SUCCESS", "FAILED"):
            break
        time.sleep(3)
    medidas = get(f"/api/measures/component?component={chave}&metricKeys=complexity,cognitive_complexity,ncloc")
    return {f"sonar_{m['metric']}": m["value"] for m in medidas["component"]["measures"]}


def cmd_linha_base(_):
    git("checkout", "-q", "--detach", COMMIT_BASE)
    ok, log = subir_api()
    if not ok:
        sys.exit(log)
    falhas, total = rodar_postman(RESULTADOS / "linha-base" / "postman.json")
    ccn, funcoes = medir_lizard()
    base = {"commit": COMMIT_BASE, "postman_total": total, "postman_falhas": sorted(falhas),
            "lizard_ccn_total": ccn, "lizard_funcoes": funcoes, **medir_sonar("conduit-base"), "ts": agora()}
    (RESULTADOS / "linha-base" / "linha-base.json").write_text(json.dumps(base, indent=2, ensure_ascii=False))
    print(json.dumps({k: v for k, v in base.items() if k != "postman_falhas"}, ensure_ascii=False))


def cmd_iniciar(a):
    id_ = f"{a.tarefa}-{a.condicao}-{a.fase}"
    if pasta(id_).exists():
        if not a.repeticao:
            sys.exit(f"{id_} já existe; repita por erro de infraestrutura com --repeticao 1")
        if git("rev-parse", "--abbrev-ref", "HEAD") == estado(id_)["branch"]:
            git("reset", "-q", "--hard")
            git("clean", "-qfd")
        pasta(id_).rename(pasta(id_).with_name(f"{id_}-descartada-r{a.repeticao}"))
    if a.fase == "v1":
        origem = COMMIT_BASE
    else:
        anterior = estado(f"{a.tarefa}-{a.condicao}-v1")
        if "commit_final" not in anterior:
            sys.exit("a v1 desta condição ainda não foi finalizada")
        origem = anterior["commit_final"]
    if git("status", "--porcelain"):
        sys.exit(f"há alterações não commitadas em {CONDUIT}")
    branch = f"exp/{id_}" + (f"-r{a.repeticao}" if a.repeticao else "")
    git("checkout", "-q", "-B", branch, origem)
    if a.condicao == "aidlc" and a.fase == "v1":
        shutil.copytree(AIDLC_RUNTIME, CONDUIT, dirs_exist_ok=True)
        git("add", "-A")
        git("commit", "-qm", "exp: instalar AI-DLC v2.12.0 (harness copilot)")
    partida = git("rev-parse", "HEAD")
    pasta(id_).mkdir(parents=True)
    (pasta(id_) / "estado.json").write_text(json.dumps(
        {"id": id_, "tarefa": a.tarefa, "tipo": a.tarefa[0], "condicao": a.condicao, "fase": a.fase,
         "executor": a.executor, "branch": branch, "origem": origem, "partida": partida}, indent=2))
    evento(id_, "inicio", branch=branch, partida=partida)
    print(f"{id_} iniciada em {branch}. Entregue ao agente só o enunciado da fase {a.fase}. Timebox: {TIMEBOX_MIN} min.")


def cmd_intervencao(a):
    evento(a.id, f"intervencao_{a.tipo}", nota=a.nota)


def eh_lacuna(criterio):
    return "-LAC" in criterio


def contar_asserts(arquivo):
    """Contagem estática usada quando a API não sobe: cada linha `HTTP` (o Hurl conta versão e status) e cada asserção das seções [Asserts]."""
    total, em_asserts = 0, False
    for linha in arquivo.read_text().splitlines():
        l = linha.strip()
        if l.startswith("HTTP"):
            total, em_asserts = total + 2, False
        elif l.startswith("["):
            em_asserts = l == "[Asserts]"
        elif not l or l.split(" ", 1)[0] in ("GET", "POST", "PUT", "DELETE", "PATCH"):
            em_asserts = False
        elif em_asserts and not l.startswith("#"):
            total += 1
    return total


def cmd_esclarecer(a):
    e = estado(a.id)
    with testes_ocultos() as (raiz, versao):
        gabarito = raiz / e["tarefa"] / e["fase"] / "esclarecimentos.md"
        texto = gabarito.read_text() if gabarito.exists() else "Sem gabarito para esta fase."
    evento(a.id, "gabarito_consultado", versao=versao)
    print(texto)
    print("\nPergunta fora do gabarito: responda só \"Decida o que for mais razoável.\"")


def cmd_pergunta(a):
    evento(a.id, "pergunta", lacuna=a.lacuna, texto=a.texto)


@contextmanager
def testes_ocultos():
    """Com TESTES_OCULTOS_REPO, clona o repositório privado do A só durante a avaliação e apaga a cópia em seguida."""
    if not OCULTOS_REPO:
        yield OCULTOS, "local"
        return
    tmp = Path(tempfile.mkdtemp(prefix="avaliacao-"))
    try:
        sh(["git", "-c", "credential.helper=",
            "-c", "credential.helper=!f() { echo username=x-access-token; echo \"password=$TESTES_OCULTOS_TOKEN\"; }; f",
            "clone", "-q", "--depth", "1", OCULTOS_REPO, str(tmp / "t")])
        yield tmp / "t", sh(["git", "-C", str(tmp / "t"), "rev-parse", "HEAD"]).stdout.strip()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def avaliar_codigo(id_, nome, n):
    e = estado(id_)
    evento(id_, f"{nome}_inicio", n=n)
    base = json.loads((RESULTADOS / "linha-base" / "linha-base.json").read_text())
    ok, log = subir_api()
    if not ok:
        with testes_ocultos() as (raiz, versao):
            arquivos = sorted((raiz / e["tarefa"] / e["fase"]).glob("*.hurl"))
            explicitos = sum(contar_asserts(f) for f in arquivos if not eh_lacuna(f.stem))
            lacunas = sum(1 for f in arquivos if eh_lacuna(f.stem))
        reg = {"n": n, "aprovado": False, "erro": "build", "criterios_falhos": ["BUILD"], "regressoes": "",
               "defeitos": explicitos, "asserts": explicitos, "lacunas_total": lacunas, "lacunas_aprovadas": 0}
        evento(id_, nome, versao=versao, **reg)
        return reg, [], log
    with testes_ocultos() as (raiz, versao):
        criterios = rodar_hurl(sorted((raiz / e["tarefa"] / e["fase"]).glob("*.hurl")), pasta(id_) / f"hurl-{n}")
    evento(id_, f"{nome}_testes", versao=versao)
    falhas_pm, _ = rodar_postman(pasta(id_) / f"postman-{n}.json")
    regressoes = sorted(falhas_pm - set(base["postman_falhas"]))
    explicitos = {c: v for c, v in criterios.items() if not eh_lacuna(c)}
    lacunas = {c: v for c, v in criterios.items() if eh_lacuna(c)}
    falhos = sorted(c for c, (_, f) in explicitos.items() if f)
    reg = {"n": n, "aprovado": bool(explicitos) and not falhos and not regressoes, "criterios_falhos": falhos,
           "regressoes": len(regressoes), "defeitos": sum(f for _, f in explicitos.values()),
           "asserts": sum(t for t, _ in explicitos.values()), "lacunas_total": len(lacunas),
           "lacunas_aprovadas": sum(1 for _, f in lacunas.values() if not f),
           "lacunas_falhas": sorted(c for c, (_, f) in lacunas.items() if f)}
    evento(id_, nome, **reg)
    return reg, regressoes, ""


def cmd_avaliar(a):
    n = sum(1 for x in eventos(a.id) if x["evento"] == "avaliacao") + 1
    reg, regressoes, log = avaliar_codigo(a.id, "avaliacao", n)
    if reg.get("erro"):
        print("REPROVADO: a aplicação não compila ou não sobe.\n" + log[-1500:])
        return
    decorrido = minutos(eventos(a.id)[0]["ts"], agora())
    print(f"{'ACEITO' if reg['aprovado'] else 'REPROVADO'} (avaliação {n}, {decorrido} min)")
    if reg["criterios_falhos"]:
        print("Critérios que falharam (repasse só os IDs ao agente):", ", ".join(reg["criterios_falhos"]))
    if regressoes:
        print(f"Regressões: {len(regressoes)} asserções que passavam no código original agora falham.")
    if decorrido > TIMEBOX_MIN:
        print("TIMEBOX ESTOURADO: finalize a execução como falha.")


def cmd_finalizar(a):
    saida = RESULTADOS / "execucoes.csv"
    if saida.exists() and saida.read_text().splitlines()[0] != ",".join(CAMPOS_CSV):
        sys.exit(f"{saida} tem colunas de outra versão do script; mova o arquivo antes de finalizar.")
    e = estado(a.id)
    git("add", "-A")
    if git("status", "--porcelain"):
        git("commit", "-qm", f"exp: estado final {a.id}")
    final = git("rev-parse", "HEAD")
    if not any(x["evento"] == "avaliacao" and x["aprovado"] for x in eventos(a.id)):
        avaliar_codigo(a.id, "avaliacao_final", "final")
    evento(a.id, "fim", commit=final)
    evs = eventos(a.id)
    inicio, fim = evs[0]["ts"], evs[-1]["ts"]
    avaliacoes = [x for x in evs if x["evento"] == "avaliacao"]
    aceite = next((x for x in avaliacoes if x["aprovado"]), None)
    ultima = aceite or next((x for x in evs if x["evento"] == "avaliacao_final"), {})
    aceite_ts = next((x["ts"] for x in evs if x["evento"] == "avaliacao_inicio" and aceite and x["n"] == aceite["n"]), None)
    lead = minutos(inicio, aceite_ts) if aceite_ts else TIMEBOX_MIN
    estouro = aceite_ts is None or lead > TIMEBOX_MIN
    humano, aberto = 0.0, None
    for x in evs:
        if x["evento"] == "intervencao_inicio":
            aberto = x["ts"]
        elif x["evento"] == "intervencao_fim" and aberto:
            humano, aberto = humano + minutos(aberto, x["ts"]), None
    perguntas = [x for x in evs if x["evento"] == "pergunta"]
    numstat = git("diff", "--numstat", e["partida"], final, "--", ".", *[f":(exclude){p}" for p in EXCLUIR_CHURN])
    adic = remov = arquivos = 0
    for l in numstat.splitlines():
        ad, rm, _ = l.split("\t", 2)
        arquivos += 1
        adic += int(ad) if ad.isdigit() else 0
        remov += int(rm) if rm.isdigit() else 0
    ccn, funcoes = medir_lizard()
    linha = {"id": a.id, "tarefa": e["tarefa"], "tipo": e["tipo"], "condicao": e["condicao"], "fase": e["fase"],
             "executor": e["executor"], "inicio": inicio, "fim": fim, "lead_time_min": min(lead, TIMEBOX_MIN),
             "timebox_estourado": estouro, "tempo_humano_min": round(humano, 2),
             "ciclos": len([x for x in avaliacoes if not x["aprovado"]]),
             "defeitos_ocultos": ultima.get("defeitos", ""), "asserts_ocultos": ultima.get("asserts", ""),
             "lacunas_total": ultima.get("lacunas_total", ""), "lacunas_aprovadas": ultima.get("lacunas_aprovadas", ""),
             "perguntas": len(perguntas), "lacunas_perguntadas": len({x["lacuna"] for x in perguntas if x["lacuna"] != "fora"}),
             "regressoes": ultima.get("regressoes", ""), "churn_adicionadas": adic, "churn_removidas": remov,
             "churn_linhas": adic + remov, "arquivos_alterados": arquivos, "lizard_ccn_total": ccn,
             "lizard_funcoes": funcoes, "tokens": a.tokens or "", "commit_final": final,
             **medir_sonar(f"conduit-{a.id}")}
    e["commit_final"] = final
    (pasta(a.id) / "estado.json").write_text(json.dumps(e, indent=2))
    novo = not saida.exists()
    with saida.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS_CSV, extrasaction="ignore")
        if novo:
            w.writeheader()
        w.writerow(linha)
    print(json.dumps(linha, ensure_ascii=False, indent=1))


def cmd_anonimizar(a):
    destino = RESULTADOS / "revisao"
    destino.mkdir(parents=True, exist_ok=True)
    arquivo_mapa = RESULTADOS / "mapa-revisao.csv"
    linhas = []
    if arquivo_mapa.exists():
        with arquivo_mapa.open() as f:
            linhas = list(csv.DictReader(f))
    ids = sorted(p.name for p in (RESULTADOS / "execucoes").iterdir() if "commit_final" in estado(p.name))
    vigentes = {(l["id"], l["commit"]) for l in linhas}
    novos = [i for i in ids if (i, estado(i)["commit_final"]) not in vigentes]
    for l in linhas:
        if l["id"] in novos:
            l["id"] += "-descartada"
    rng = random.Random(a.semente + len(linhas))
    livres = [c for c in range(100, 1000) if f"R{c}" not in {l["codigo"] for l in linhas}]
    for id_, cod in zip(novos, rng.sample(livres, len(novos))):
        e = estado(id_)
        linhas.append({"codigo": f"R{cod}", "id": id_, "commit": e["commit_final"]})
        diff = git("diff", e["partida"], e["commit_final"], "--", ".", *[f":(exclude){p}" for p in EXCLUIR_CHURN])
        (destino / f"R{cod}.diff").write_text(diff + "\n")
    with arquivo_mapa.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["codigo", "id", "commit"])
        w.writeheader()
        w.writerows(linhas)
    print(f"{len(novos)} diffs novos em {destino}; o mapa fica em {arquivo_mapa} e não vai para o revisor.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("linha-base").set_defaults(f=cmd_linha_base)
    i = s.add_parser("iniciar")
    i.add_argument("--tarefa", required=True)
    i.add_argument("--condicao", choices=["controle", "aidlc"], required=True)
    i.add_argument("--fase", choices=["v1", "v2"], required=True)
    i.add_argument("--executor", default="C")
    i.add_argument("--repeticao", type=int, default=0)
    i.set_defaults(f=cmd_iniciar)
    h = s.add_parser("intervencao")
    h.add_argument("--id", required=True)
    h.add_argument("--tipo", choices=["inicio", "fim"], required=True)
    h.add_argument("--nota", default="")
    h.set_defaults(f=cmd_intervencao)
    g = s.add_parser("esclarecer")
    g.add_argument("--id", required=True)
    g.set_defaults(f=cmd_esclarecer)
    q = s.add_parser("pergunta")
    q.add_argument("--id", required=True)
    q.add_argument("--lacuna", required=True, help="ID da lacuna do gabarito, ou 'fora'")
    q.add_argument("--texto", default="")
    q.set_defaults(f=cmd_pergunta)
    v = s.add_parser("avaliar")
    v.add_argument("--id", required=True)
    v.set_defaults(f=cmd_avaliar)
    f = s.add_parser("finalizar")
    f.add_argument("--id", required=True)
    f.add_argument("--tokens", type=int)
    f.set_defaults(f=cmd_finalizar)
    n = s.add_parser("anonimizar")
    n.add_argument("--semente", type=int, default=20261224)
    n.set_defaults(f=cmd_anonimizar)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
