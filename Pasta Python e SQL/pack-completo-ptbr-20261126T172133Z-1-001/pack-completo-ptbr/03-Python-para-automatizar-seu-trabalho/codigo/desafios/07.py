# desafio-07.py — vendas por filial e trimestre, com o % que cada filial representa
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
ENTRADA = BASE / "saidas" / "consolidado-limpo.xlsx"

df = pd.read_excel(ENTRADA)
df["Trimestre"] = "T" + df["Data"].dt.quarter.astype(str)     # 1 → "T1"

tabela = pd.pivot_table(df, index="Filial", columns="Trimestre", values="Total",
                        aggfunc="sum", fill_value=0, margins=True, margins_name="Total")
tabela.columns.name = None
tabela["% do ano"] = (tabela["Total"] / tabela.loc["Total", "Total"] * 100).round(1)

print(tabela.to_string())
