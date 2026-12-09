# 13.py — desafio 13: cartas a partir do clientes.csv, só para quem deve, com o CNPJ no nome do arquivo
import csv
import re
from datetime import date
from pathlib import Path
from docxtpl import DocxTemplate

BASE = Path(__file__).parent
MODELO = BASE / "exemplo" / "modelo-carta.docx"
DADOS = BASE / "exemplo" / "clientes.csv"
SAIDA = BASE / "saidas" / "cartas-csv"
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho",
         "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]

SAIDA.mkdir(parents=True, exist_ok=True)
hoje = date.today()
geradas, pulados = 0, []
with open(DADOS, encoding="utf-8", newline="") as arquivo:
    for cliente in csv.DictReader(arquivo):           # cada linha é um dicionário, como com o openpyxl
        divida = float(cliente["divida"])             # no CSV tudo chega como texto
        if divida == 0:
            pulados.append(cliente["razao_social"])
            continue
        doc = DocxTemplate(MODELO)
        doc.render({
            "data": f"{hoje.day} de {MESES[hoje.month - 1]} de {hoje.year}",
            "contato": cliente["contato"],
            "razao_social": cliente["razao_social"],
            "divida": f"{divida:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
        })
        so_digitos = re.sub(r"\D", "", cliente["cnpj"])  # a barra do CNPJ não pode ir no nome do arquivo
        doc.save(SAIDA / f"carta-{so_digitos}.docx")
        geradas += 1
print(f"Pronto: {geradas} cartas em {SAIDA.name}/. Sem dívida (pulados): {', '.join(pulados)}")
