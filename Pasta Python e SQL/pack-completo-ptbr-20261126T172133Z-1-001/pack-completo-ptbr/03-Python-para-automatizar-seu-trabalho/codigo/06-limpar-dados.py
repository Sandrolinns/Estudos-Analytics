# limpar.py — limpa a aba Dados do consolidado.xlsx e salva consolidado-limpo.xlsx
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
ENTRADA = BASE / "saidas" / "consolidado.xlsx"
SAIDA = BASE / "saidas" / "consolidado-limpo.xlsx"
TEXTOS = ["Filial", "Vendedor"]   # colunas que são digitadas à mão


def limpar(df):
    """Devolve uma cópia limpa: textos padronizados, datas de verdade, totais completos, sem duplicados."""
    df = df.copy()
    # 1) textos: sem espaços sobrando e com Inicial Maiúscula ("  JULIANA FERREIRA " → "Juliana Ferreira")
    for col in TEXTOS:
        df[col] = df[col].str.strip().str.title()
    # 2) datas: as que vieram como texto DD/MM/AAAA viram datas de verdade
    df["Data"] = pd.to_datetime(df["Data"], format="mixed", dayfirst=True)
    # 3) números: quantidade para número e total vazio = quantidade × preço
    df["Quantidade"] = pd.to_numeric(df["Quantidade"])
    sem_total = df["Total"].isna()
    df.loc[sem_total, "Total"] = df["Quantidade"] * df["Preço unitário"]
    df["Total"] = df["Total"].astype(int)
    # 4) duplicados exatos (a mesma linha duas vezes) e ordem por data
    df = df.drop_duplicates().sort_values("Data").reset_index(drop=True)
    return df


if __name__ == "__main__":
    df = pd.read_excel(ENTRADA, sheet_name="Dados")
    print(f"Antes:  {len(df)} linhas · {df['Vendedor'].nunique()} vendedores diferentes · "
          f"{(df['Data'].map(type) == str).sum()} datas como texto · "
          f"{df['Total'].isna().sum()} totais vazios")
    limpo = limpar(df)
    print(f"Depois: {len(limpo)} linhas · {limpo['Vendedor'].nunique()} vendedores diferentes · "
          f"{(limpo['Data'].map(type) == str).sum()} datas como texto · "
          f"{limpo['Total'].isna().sum()} totais vazios · {len(df) - len(limpo)} linhas repetidas removidas")
    print("Vendedores:", ", ".join(sorted(limpo["Vendedor"].unique())))
    limpo.to_excel(SAIDA, index=False)
    print(f"Pronto: {SAIDA.name}")
