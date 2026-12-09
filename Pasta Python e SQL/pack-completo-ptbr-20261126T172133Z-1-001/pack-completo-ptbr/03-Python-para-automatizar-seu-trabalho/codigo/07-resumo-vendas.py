# resumo.py — monta o resumo de vendas por mês, vendedor e produto em resumo-vendas.xlsx
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
ENTRADA = BASE / "saidas" / "consolidado-limpo.xlsx"
SAIDA = BASE / "saidas" / "resumo-vendas.xlsx"

df = pd.read_excel(ENTRADA)
df["Mês"] = df["Data"].dt.strftime("%Y-%m")     # 2026-03-15 → "2026-03"

# 1) por mês: quantas vendas, quanto faturou, ticket médio e % do ano
por_mes = (df.groupby("Mês")
             .agg(Vendas=("Total", "size"), Total=("Total", "sum"))
             .reset_index())
por_mes["Ticket médio"] = (por_mes["Total"] / por_mes["Vendas"]).round(0).astype(int)
por_mes["% do ano"] = (por_mes["Total"] / por_mes["Total"].sum() * 100).round(1)

# 2) por vendedor e mês: a tabela dinâmica, com linha e coluna de totais
por_vendedor = pd.pivot_table(df, index="Vendedor", columns="Mês", values="Total",
                              aggfunc="sum", fill_value=0,
                              margins=True, margins_name="Total")
por_vendedor.columns.name = None
por_vendedor = por_vendedor.reset_index()

# 3) por produto: unidades e total, do maior para o menor
por_produto = (df.groupby("Produto")
                 .agg(Unidades=("Quantidade", "sum"), Total=("Total", "sum"))
                 .sort_values("Total", ascending=False)
                 .reset_index())
por_produto["% do total"] = (por_produto["Total"] / por_produto["Total"].sum() * 100).round(1)

with pd.ExcelWriter(SAIDA, engine="openpyxl") as escritor:
    por_mes.to_excel(escritor, sheet_name="Resumo", index=False)
    por_vendedor.to_excel(escritor, sheet_name="Vendedores", index=False)
    por_produto.to_excel(escritor, sheet_name="Produtos", index=False)
    df.drop(columns="Mês").to_excel(escritor, sheet_name="Dados", index=False)

print(por_mes.to_string(index=False))
print(f"\nTotal do ano: R$ {por_mes['Total'].sum():,.0f}".replace(",", "."))
print("Melhor vendedor:", por_vendedor.iloc[:-1].set_index("Vendedor")["Total"].idxmax())
print("Top 3 produtos:", ", ".join(por_produto["Produto"].head(3)))
print(f"Pronto: {SAIDA.name} (abas Resumo, Vendedores, Produtos e Dados)")
