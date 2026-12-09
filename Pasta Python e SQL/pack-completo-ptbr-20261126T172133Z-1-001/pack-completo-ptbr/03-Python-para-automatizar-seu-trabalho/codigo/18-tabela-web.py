# tabela_web.py — baixa uma tabela de uma página pública e salva no Excel
from pathlib import Path
from io import StringIO
import re
import requests
import pandas as pd

BASE = Path(__file__).parent
URL = "https://pt.wikipedia.org/wiki/Lista_de_municípios_do_Brasil_acima_de_cem_mil_habitantes"
PALAVRA_CHAVE = "Município"               # texto que está na tabela que queremos
COLUNA_NUMERICA = "População"
DESTINO = BASE / "saidas" / "municipios.xlsx"
# A Wikipédia pede identificação: um User-Agent descritivo, não o de um navegador
CABECALHOS = {"User-Agent": "caderno-python-escritorio/1.0 (uso educacional)"}


def baixar_html(url):
    resposta = requests.get(url, headers=CABECALHOS, timeout=20)
    resposta.raise_for_status()
    return resposta.text


def para_numero(texto):
    """'11 451 999' ou '1.705.741' → 11451999. Se não der, fica vazio."""
    limpo = str(texto).replace("\xa0", "").replace(" ", "").replace(".", "")
    return int(limpo) if limpo.isdigit() else None


def main():
    DESTINO.parent.mkdir(exist_ok=True)
    html = baixar_html(URL)
    tabelas = pd.read_html(StringIO(html), match=PALAVRA_CHAVE)
    print(f"Tabelas que contêm '{PALAVRA_CHAVE}': {len(tabelas)}")
    tabela = tabelas[0].dropna(how="all")         # tira linhas totalmente vazias
    # tira as notas de rodapé dos nomes das colunas: "População[1]" → "População"
    tabela.columns = [re.sub(r"\[\d+\]", "", str(c)).strip() for c in tabela.columns]
    tabela[COLUNA_NUMERICA] = tabela[COLUNA_NUMERICA].map(para_numero)
    tabela = tabela.sort_values(COLUNA_NUMERICA, ascending=False)
    print(tabela[["Município", "Unidade federativa", COLUNA_NUMERICA]].head(5).to_string(index=False))
    tabela.to_excel(DESTINO, index=False)
    print(f"Pronto: {DESTINO.name} ({len(tabela)} linhas, {len(tabela.columns)} colunas)")


if __name__ == "__main__":
    main()
