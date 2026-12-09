# comparar.py — compara duas versões da lista de preços e salva as diferenças num Excel
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
ONTEM = BASE / "exemplo" / "precos" / "lista-ontem.xlsx"
HOJE = BASE / "exemplo" / "precos" / "lista-hoje.xlsx"
SAIDA = BASE / "saidas" / "diferencas-precos.xlsx"
CHAVE = "Código"      # a coluna que identifica cada linha nas duas versões

ontem = pd.read_excel(ONTEM).set_index(CHAVE)
hoje = pd.read_excel(HOJE).set_index(CHAVE)

incluidos = hoje[~hoje.index.isin(ontem.index)]
removidos = ontem[~ontem.index.isin(hoje.index)]

comuns = ontem.index.intersection(hoje.index)
alterados = ontem.loc[comuns].compare(hoje.loc[comuns], result_names=("ontem", "hoje"))
alterados.columns = [f"{coluna} {versao}" for coluna, versao in alterados.columns]
alterados.insert(0, "Produto", hoje.loc[alterados.index, "Produto"])
if "Preço hoje" in alterados.columns:
    alterados["Variação %"] = ((alterados["Preço hoje"] / alterados["Preço ontem"] - 1) * 100).round(1)

print(f"Ontem: {len(ontem)} produtos · Hoje: {len(hoje)} produtos")
print(f"\nAlterados ({len(alterados)}):")
print(alterados.to_string())
print(f"\nIncluídos ({len(incluidos)}):")
print(incluidos.to_string())
print(f"\nRemovidos ({len(removidos)}):")
print(removidos.to_string())

SAIDA.parent.mkdir(exist_ok=True)
with pd.ExcelWriter(SAIDA, engine="openpyxl") as escritor:
    alterados.to_excel(escritor, sheet_name="Alterados")
    incluidos.to_excel(escritor, sheet_name="Incluídos")
    removidos.to_excel(escritor, sheet_name="Removidos")
print(f"\nPronto: {SAIDA.name}")
