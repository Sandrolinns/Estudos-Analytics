# desafio-09.py — uma tabela só com todas as mudanças de preço: Código, Produto, Situação, Preço ontem, Preço hoje
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
ONTEM = BASE / "exemplo" / "precos" / "lista-ontem.xlsx"
HOJE = BASE / "exemplo" / "precos" / "lista-hoje.xlsx"
SAIDA = BASE / "saidas" / "mudancas-precos.xlsx"

ontem = pd.read_excel(ONTEM).set_index("Código")
hoje = pd.read_excel(HOJE).set_index("Código")

# outer: fica com todos os códigos, estejam numa lista só ou nas duas
tudo = ontem.join(hoje, how="outer", lsuffix=" ontem", rsuffix=" hoje")
tudo["Produto"] = tudo["Produto hoje"].fillna(tudo["Produto ontem"])

situacao = pd.Series("sem mudança", index=tudo.index)
situacao.loc[tudo["Preço ontem"].isna()] = "incluído"
situacao.loc[tudo["Preço hoje"].isna()] = "removido"
situacao.loc[tudo["Preço ontem"].notna() & tudo["Preço hoje"].notna() & (tudo["Preço ontem"] != tudo["Preço hoje"])] = "alterado"
tudo["Situação"] = situacao

mudancas = tudo[tudo["Situação"] != "sem mudança"][["Produto", "Situação", "Preço ontem", "Preço hoje"]].sort_index()
print(mudancas.to_string())
SAIDA.parent.mkdir(exist_ok=True)
mudancas.to_excel(SAIDA, sheet_name="Mudanças")
print(f"Pronto: {SAIDA.name}")
