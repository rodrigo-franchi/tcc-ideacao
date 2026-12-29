"""Sorteia a ordem das condições por tarefa, balanceada por tipo (2 de cada ordem em N e em L)."""
import csv
import random
from pathlib import Path

SEMENTE = 20261224
TAREFAS = {"N": ["N1", "N2", "N3", "N4"], "L": ["L1", "L2", "L3", "L4"]}
SAIDA = Path(__file__).resolve().parent.parent.parent / "docs" / "protocolo" / "ordem.csv"


def sortear(semente=SEMENTE):
    rng = random.Random(semente)
    linhas = []
    for tipo, tarefas in TAREFAS.items():
        primeiras = ["controle", "controle", "aidlc", "aidlc"]
        rng.shuffle(primeiras)
        for tarefa, primeira in zip(tarefas, primeiras):
            segunda = "aidlc" if primeira == "controle" else "controle"
            linhas.append({"tarefa": tarefa, "tipo": tipo, "primeira": primeira, "segunda": segunda, "semente": semente})
    ordem_tarefas = [l["tarefa"] for l in linhas]
    rng.shuffle(ordem_tarefas)
    for l in linhas:
        l["sequencia"] = ordem_tarefas.index(l["tarefa"]) + 1
    return sorted(linhas, key=lambda l: l["sequencia"])


if __name__ == "__main__":
    linhas = sortear()
    with SAIDA.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["sequencia", "tarefa", "tipo", "primeira", "segunda", "semente"])
        w.writeheader()
        w.writerows(linhas)
    print(f"ok {SAIDA}")
