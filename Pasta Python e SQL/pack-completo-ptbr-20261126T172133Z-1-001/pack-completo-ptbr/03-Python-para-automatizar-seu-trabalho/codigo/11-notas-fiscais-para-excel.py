# 11-notas-fiscais-para-excel.py — lê uma pasta de notas fiscais em PDF e passa número, data, CNPJ e total para notas-fiscais.xlsx
import re
from datetime import datetime
from pathlib import Path
from pypdf import PdfReader
from openpyxl import Workbook

BASE = Path(__file__).parent
PASTA = BASE / "exemplo" / "notas-fiscais"
SAIDA = BASE / "saidas" / "notas-fiscais.xlsx"

# O que procurar no texto de cada nota. O que está entre parênteses é o que fica.
PADROES = {
    "numero": r"Nº (\d{3}\.\d{3}\.\d{3})",
    "data": r"Data de emissão: (\d{2}/\d{2}/\d{4})",
    "cnpj": r"CNPJ: (\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2})",   # com dois-pontos: o CNPJ do cliente, não o nosso
    "total": r"TOTAL: R\$ ([\d.]+,\d{2})",
}


def reais(valor):
    """2280.0 -> '2.280,00' (formato brasileiro)."""
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def ler_nota(caminho):
    """Devolve um dicionário com os dados de uma nota fiscal (None no que não encontrar)."""
    texto = "".join(pagina.extract_text() for pagina in PdfReader(caminho).pages)
    dados = {"arquivo": caminho.name}
    for campo, padrao in PADROES.items():
        ocorrencia = re.search(padrao, texto)
        dados[campo] = ocorrencia.group(1) if ocorrencia else None
    if dados["data"]:
        dados["data"] = datetime.strptime(dados["data"], "%d/%m/%Y")
    if dados["total"]:
        dados["total"] = float(dados["total"].replace(".", "").replace(",", "."))
    dados["sem_texto"] = not texto.strip()       # True se for uma digitalização sem texto
    return dados


def salvar_excel(linhas, saida):
    wb = Workbook()
    aba = wb.active
    aba.title = "Notas fiscais"
    aba.append(["Arquivo", "Número", "Data", "CNPJ", "Total"])
    for n in linhas:
        aba.append([n["arquivo"], n["numero"], n["data"], n["cnpj"], n["total"]])
    for celula in aba["C"][1:]:
        celula.number_format = "DD/MM/YYYY"
    for celula in aba["E"][1:]:
        celula.number_format = '"R$" #,##0.00'
    aba.append(["", "", "", "TOTAL", f"=SUM(E2:E{len(linhas) + 1})"])
    aba[f"E{len(linhas) + 2}"].number_format = '"R$" #,##0.00'
    for coluna, largura in zip("ABCDE", (30, 16, 12, 20, 16)):
        aba.column_dimensions[coluna].width = largura
    aba.freeze_panes = "A2"
    saida.parent.mkdir(parents=True, exist_ok=True)
    wb.save(saida)


if __name__ == "__main__":
    linhas = []
    for arquivo in sorted(PASTA.glob("*.pdf")):
        dados = ler_nota(arquivo)
        faltam = [campo for campo in PADROES if dados[campo] is None]
        if dados["sem_texto"]:
            print(f"  ! {arquivo.name}: sem texto (digitalizada?), fica com células vazias")
        elif faltam:
            print(f"  ! {arquivo.name}: não encontrei {', '.join(faltam)}")
        else:
            print(f"  ✓ {arquivo.name}: {dados['numero']}  {dados['data']:%d/%m/%Y}  R$ {reais(dados['total'])}")
        linhas.append(dados)
    salvar_excel(linhas, SAIDA)
    total = sum(n["total"] or 0 for n in linhas)
    print(f"Pronto: {SAIDA.name} ({len(linhas)} notas fiscais, total R$ {reais(total)})")
