import csv
import json
from datetime import datetime


def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def chave(gasto):
    """O que identifica um gasto: mesma data, descrição e valor = mesmo gasto."""
    return (gasto["data"], gasto["descricao"].strip().lower(), round(gasto["valor"], 2))

existentes = [
    {"data": "2026-09-03", "categoria": "comida", "valor": 412.3, "descricao": "Supermercado Extra"},
    {"data": "2026-09-05", "categoria": "saúde", "valor": 89.9, "descricao": "Drogasil"},
]
with open("gastos.json", "w", encoding="utf-8") as arquivo:
    json.dump(existentes, arquivo, indent=2, ensure_ascii=False)

with open("extrato_banco.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["data", "descricao", "valor"])
    escritor.writerows([["03/09/2026", "SUPERMERCADO EXTRA", "-412,30"],
                        ["09/09/2026", "POSTO SHELL", "-250,00"],
                        ["09/09/2026", "POSTO SHELL", "-250,00"],
                        ["12/09/2026", "SALARIO SETEMBRO", "3.920,00"],
                        ["15/09/2026", "NETFLIX.COM", "-44,90"],
                        ["15/09/2026", "Netflix.com", "-44,90"]])

with open("gastos.json", encoding="utf-8") as arquivo:
    gastos = json.load(arquivo)
vistos = set()
for gasto in gastos:
    vistos.add(chave(gasto))

importados = 0
duplicados = 0
with open("extrato_banco.csv", newline="", encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        valor = float(linha["valor"].replace(".", "").replace(",", "."))
        if valor > 0:
            continue                                   # uma entrada não é um gasto
        data = datetime.strptime(linha["data"], "%d/%m/%Y").strftime("%Y-%m-%d")
        novo = {"data": data, "categoria": "outros", "valor": -valor,
                "descricao": linha["descricao"].strip().capitalize()}
        if chave(novo) in vistos:
            duplicados = duplicados + 1
            print(f"  Duplicado, pulando: {data} {novo['descricao']} {reais(novo['valor'])}")
            continue
        vistos.add(chave(novo))
        gastos.append(novo)
        importados = importados + 1

with open("gastos.json", "w", encoding="utf-8") as arquivo:
    json.dump(gastos, arquivo, indent=2, ensure_ascii=False)

print(f"Importados: {importados}, duplicados: {duplicados}, total no Meus Gastos: {len(gastos)}")
for gasto in sorted(gastos, key=lambda g: g["data"]):
    print(f"{gasto['data']}  {gasto['categoria']:<10} {reais(gasto['valor']):>13}  {gasto['descricao']}")
