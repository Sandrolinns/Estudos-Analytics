# desafio-18.py — a mesma tabela da web + uma aba "Por estado" com totais
from pathlib import Path
from io import StringIO
import re
import requests
import pandas as pd

BASE = Path(__file__).parent
DESTINO = BASE / "saidas" / "municipios-por-estado.xlsx"
URL = "https://pt.wikipedia.org/wiki/Lista_de_municípios_do_Brasil_acima_de_cem_mil_habitantes"
CABECALHOS = {"User-Agent": "caderno-python-escritorio/1.0 (uso educacional)"}


def para_numero(texto):
    limpo = str(texto).replace("\xa0", "").replace(" ", "").replace(".", "")
    return int(limpo) if limpo.isdigit() else None


def main():
    html = requests.get(URL, headers=CABECALHOS, timeout=20).text
    tabela = pd.read_html(StringIO(html), match="Município")[0].dropna(how="all")
    tabela.columns = [re.sub(r"\[\d+\]", "", str(c)).strip() for c in tabela.columns]
    tabela["População"] = tabela["População"].map(para_numero)
    por_estado = (tabela.groupby("Unidade federativa")["População"]
                  .agg(Municipios="count", Populacao="sum")
                  .sort_values("Populacao", ascending=False)
                  .reset_index())
    with pd.ExcelWriter(DESTINO) as escritor:
        tabela.to_excel(escritor, sheet_name="Tabela", index=False)
        por_estado.to_excel(escritor, sheet_name="Por estado", index=False)
    print(por_estado.head(5).to_string(index=False))
    print(f"Pronto: {DESTINO.name} com 2 abas")


if __name__ == "__main__":
    main()
