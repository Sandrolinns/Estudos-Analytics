# desafio-20.py — acrescenta ao Resumo do relatório a comparação com o mês anterior
import json
from pathlib import Path
import pandas as pd
from openpyxl import load_workbook

BASE = Path(__file__).parent
CONFIG = json.loads((BASE / "config.json").read_text(encoding="utf-8"))
MES = CONFIG["mes"]
SAIDAS = BASE / CONFIG["saidas"]
RELATORIO = SAIDAS / f"relatorio-{MES}.xlsx"


def reais(valor):
    """612530 → 'R$ 612.530'"""
    return "R$ " + f"{valor:,.0f}".replace(",", ".")


df = pd.read_excel(SAIDAS / "consolidado.xlsx", sheet_name="Dados")
df["Data"] = pd.to_datetime(df["Data"], format="mixed", dayfirst=True)
df["Quantidade"] = pd.to_numeric(df["Quantidade"])
df.loc[df["Total"].isna(), "Total"] = df["Quantidade"] * df["Preço unitário"]
df = df.drop_duplicates()
df["Mês"] = df["Data"].dt.strftime("%Y-%m")

anterior = (pd.Period(MES) - 1).strftime("%Y-%m")      # "2026-03" → "2026-02"
total_mes = df.loc[df["Mês"] == MES, "Total"].sum()
total_ant = df.loc[df["Mês"] == anterior, "Total"].sum()
variacao = (total_mes / total_ant - 1) * 100 if total_ant else None

livro = load_workbook(RELATORIO)
resumo = livro["Resumo"]
resumo.append([f"Total {anterior}", float(total_ant)])
resumo.cell(resumo.max_row, 2).number_format = '"R$" #,##0'
resumo.append(["Variação vs. mês anterior", f"{variacao:+.1f} %" if variacao is not None else "sem dados"])
livro.save(RELATORIO)

texto_variacao = f"{variacao:+.1f} %".replace(".", ",") if variacao is not None else "sem dados"
print(f"{MES}: {reais(total_mes)} · {anterior}: {reais(total_ant)} · variação {texto_variacao}")
