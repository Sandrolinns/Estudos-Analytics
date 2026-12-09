# 13-cartas-a-partir-de-modelo.py — gera uma carta .docx para cada linha da planilha a partir de um modelo do Word
import re
import unicodedata
from datetime import date
from pathlib import Path
from openpyxl import load_workbook
from docxtpl import DocxTemplate

BASE = Path(__file__).parent
MODELO = BASE / "exemplo" / "modelo-carta.docx"
DADOS = BASE / "exemplo" / "dados-cartas.xlsx"
SAIDA = BASE / "saidas" / "cartas"

MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho",
         "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]


def data_por_extenso(dia):
    """date(2026, 10, 2) -> '2 de outubro de 2026'"""
    return f"{dia.day} de {MESES[dia.month - 1]} de {dia.year}"


def reais(valor):
    """740 -> '740,00'"""
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def nome_arquivo(texto):
    """'Ferragens O Parafuso' -> 'ferragens-o-parafuso' (serve para nomear arquivos sem surpresas)"""
    sem_acentos = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", sem_acentos.lower()).strip("-")


def ler_planilha(caminho):
    """Devolve uma lista de dicionários, um por linha, com os cabeçalhos como chaves."""
    aba = load_workbook(caminho).active
    linhas = aba.iter_rows(values_only=True)
    cabecalhos = next(linhas)                     # a primeira linha são os nomes das colunas
    return [dict(zip(cabecalhos, linha)) for linha in linhas if linha[0]]


if __name__ == "__main__":
    SAIDA.mkdir(parents=True, exist_ok=True)
    clientes = ler_planilha(DADOS)
    hoje = data_por_extenso(date.today())
    for cliente in clientes:
        doc = DocxTemplate(MODELO)                # é aberto de novo, limpo, para cada carta
        doc.render({
            "data": hoje,
            "contato": cliente["contato"],
            "razao_social": cliente["razao_social"],
            "divida": reais(cliente["divida"]),
        })
        arquivo = SAIDA / f"carta-{nome_arquivo(cliente['razao_social'])}.docx"
        doc.save(arquivo)
        print(f"  {arquivo.name}  ({cliente['contato']}, R$ {reais(cliente['divida'])})")
    print(f"Pronto: {len(clientes)} cartas em {SAIDA.name}/")
