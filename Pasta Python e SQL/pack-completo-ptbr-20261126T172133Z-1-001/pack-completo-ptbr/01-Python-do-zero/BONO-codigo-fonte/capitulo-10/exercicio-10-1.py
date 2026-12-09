# Capítulo 10 — Solução do exercício 10.1

import csv

totais = {}                                    # mês -> valor acumulado
with open("vendas.csv", newline="", encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        mes = linha["data"][:7]                # "2026-03-02" -> "2026-03"
        valor = int(linha["quantidade"]) * int(linha["preco"])
        totais[mes] = totais.get(mes, 0) + valor

for mes, total in sorted(totais.items()):
    print(f"{mes}: R$ {total:,}".replace(",", "."))
