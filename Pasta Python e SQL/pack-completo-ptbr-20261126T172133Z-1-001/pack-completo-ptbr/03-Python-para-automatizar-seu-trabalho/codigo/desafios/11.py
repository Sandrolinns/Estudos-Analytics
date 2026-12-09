# 11.py — desafio 11: coluna Cliente e aba «Por cliente» com o total faturado para cada um
import re
from pathlib import Path
from pypdf import PdfReader
from openpyxl import Workbook

BASE = Path(__file__).parent
PASTA = BASE / "exemplo" / "notas-fiscais"


def reais(valor):
    """16700.0 -> '16.700,00'"""
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


totais = {}                                   # {cliente: total acumulado}
linhas = []
for arquivo in sorted(PASTA.glob("*.pdf")):
    texto = PdfReader(arquivo).pages[0].extract_text()
    cliente = re.search(r"Cliente: (.+)", texto).group(1).strip()
    total = re.search(r"TOTAL: R\$ ([\d.]+,\d{2})", texto).group(1)
    total = float(total.replace(".", "").replace(",", "."))
    linhas.append([arquivo.name, cliente, total])
    totais[cliente] = totais.get(cliente, 0) + total   # se ainda não estava, começa em 0

wb = Workbook()
aba = wb.active
aba.title = "Notas fiscais"
aba.append(["Arquivo", "Cliente", "Total"])
for linha in linhas:
    aba.append(linha)

resumo = wb.create_sheet("Por cliente")
resumo.append(["Cliente", "Notas", "Total"])
for cliente, total in sorted(totais.items(), key=lambda par: par[1], reverse=True):
    quantidade = sum(1 for linha in linhas if linha[1] == cliente)
    resumo.append([cliente, quantidade, total])
    print(f"{cliente:<30} {quantidade:>2} notas  R$ {reais(total):>10}")
(BASE / "saidas").mkdir(exist_ok=True)
wb.save(BASE / "saidas" / "notas-por-cliente.xlsx")
