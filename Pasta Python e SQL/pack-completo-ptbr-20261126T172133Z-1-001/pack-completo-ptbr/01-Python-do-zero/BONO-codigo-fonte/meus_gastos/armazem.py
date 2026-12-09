# armazem.py — ler e escrever gastos.json, exportar CSV
import csv
import json

from modelos import de_dict

ARQUIVO = "gastos.json"


def carregar():
    try:
        with open(ARQUIVO, encoding="utf-8") as arquivo:
            return [de_dict(d) for d in json.load(arquivo)]
    except FileNotFoundError:
        return []


def salvar(gastos):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump([g.para_dict() for g in gastos], arquivo,
                  ensure_ascii=False, indent=2)


def exportar_csv(gastos, nome="gastos.csv"):
    with open(nome, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["data", "categoria", "valor", "descricao"])
        for g in gastos:
            escritor.writerow([g.data, g.categoria, g.valor, g.descricao])
