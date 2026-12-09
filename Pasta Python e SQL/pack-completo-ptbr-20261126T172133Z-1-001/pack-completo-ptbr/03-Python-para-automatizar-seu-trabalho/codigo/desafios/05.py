# desafio-05.py — igual ao consolidar.py, mas com a coluna Mês tirada do nome do arquivo
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
PASTA = BASE / "exemplo" / "vendas"
SAIDA = BASE / "saidas" / "consolidado-com-mes.xlsx"

partes = []
for arquivo in sorted(PASTA.glob("vendas-*.xlsx")):
    df = pd.read_excel(arquivo)
    df["Origem"] = arquivo.name
    df["Mês"] = arquivo.stem[-7:]        # "vendas-2026-03" → "2026-03"
    partes.append(df)

tudo = pd.concat(partes, ignore_index=True)
quebrada = tudo["Data"].isna() | pd.to_numeric(tudo["Quantidade"], errors="coerce").isna()
dados = tudo[~quebrada]

print(dados["Mês"].value_counts().sort_index().to_string())
SAIDA.parent.mkdir(exist_ok=True)
dados.to_excel(SAIDA, index=False)
print(f"Pronto: {SAIDA.name}")
