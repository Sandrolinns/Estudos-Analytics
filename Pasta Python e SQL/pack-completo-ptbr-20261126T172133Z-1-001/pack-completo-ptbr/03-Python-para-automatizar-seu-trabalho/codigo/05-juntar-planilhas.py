# consolidar.py — junta todas as planilhas de exemplo/vendas/ em saidas/consolidado.xlsx
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
PASTA = BASE / "exemplo" / "vendas"
SAIDA = BASE / "saidas" / "consolidado.xlsx"
COLUNAS = ["Data", "Filial", "Vendedor", "Produto",
           "Quantidade", "Preço unitário", "Total"]

partes = []
for arquivo in sorted(PASTA.glob("vendas-*.xlsx")):
    df = pd.read_excel(arquivo)
    faltam = [c for c in COLUNAS if c not in df.columns]
    if faltam:
        print(f"PULANDO {arquivo.name}: faltam as colunas {faltam}")
        continue
    df = df[COLUNAS]             # mesmas colunas e mesma ordem em todas
    df["Origem"] = arquivo.name  # para saber de onde saiu cada linha
    partes.append(df)
    print(f"Lendo {arquivo.name}: {len(df)} linhas")

tudo = pd.concat(partes, ignore_index=True)

# linhas quebradas: sem data, ou com uma quantidade que não é número
sem_data = tudo["Data"].isna()
sem_quantidade = pd.to_numeric(tudo["Quantidade"], errors="coerce").isna()
quebrada = sem_data | sem_quantidade

dados = tudo[~quebrada]
revisar = tudo[quebrada].copy()
revisar["Motivo"] = "sem data ou quantidade que não é número"

SAIDA.parent.mkdir(exist_ok=True)
with pd.ExcelWriter(SAIDA, engine="openpyxl") as escritor:
    dados.to_excel(escritor, sheet_name="Dados", index=False)
    revisar.to_excel(escritor, sheet_name="Revisar", index=False)

print(f"Pronto: {SAIDA.name} ({len(dados)} linhas em Dados, {len(revisar)} em Revisar)")
