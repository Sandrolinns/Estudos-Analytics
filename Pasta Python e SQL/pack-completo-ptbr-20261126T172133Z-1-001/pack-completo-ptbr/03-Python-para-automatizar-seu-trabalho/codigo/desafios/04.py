# desafio-04.py — buscar_texto.py que também procura dentro dos .xlsx (todas as abas)
from pathlib import Path
import csv
import logging
from docx import Document
from pypdf import PdfReader
from openpyxl import load_workbook          # NOVO

PASTA = Path(__file__).parent / "exemplo"
BUSCAR = "Parafuso"
RELATORIO = Path(__file__).parent / "resultados.csv"
logging.getLogger("pypdf").setLevel(logging.ERROR)


def ler_texto(arquivo):
    tipo = arquivo.suffix.lower()
    if tipo in (".txt", ".csv", ".md"):
        try:
            return arquivo.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            return arquivo.read_text(encoding="latin-1")
    if tipo == ".docx":
        return "\n".join(p.text for p in Document(arquivo).paragraphs)
    if tipo == ".pdf":
        return "\n".join(pagina.extract_text() or "" for pagina in PdfReader(arquivo).pages)
    if tipo == ".xlsx":                                                   # NOVO: uma linha de texto por linha da planilha
        livro = load_workbook(arquivo, read_only=True, data_only=True)    # data_only: valores, não fórmulas
        linhas = []
        for aba in livro:
            for linha in aba.iter_rows(values_only=True):
                linhas.append(f"[{aba.title}] " + " | ".join(str(c) for c in linha if c is not None))
        livro.close()
        return "\n".join(linhas)
    return ""


resultados = []
revisados = 0
ilegiveis = []
for arquivo in sorted(PASTA.rglob("*")):
    if not arquivo.is_file() or arquivo.name.startswith("~$"):
        continue
    nome = arquivo.relative_to(PASTA).as_posix()
    try:
        texto = ler_texto(arquivo)
    except Exception:
        ilegiveis.append(nome)
        continue
    if not texto:
        continue
    revisados += 1
    for numero, linha in enumerate(texto.splitlines(), 1):
        if BUSCAR.lower() in linha.lower():
            resultados.append([nome, numero, linha.strip()])
            print(f"{nome:28} linha {numero}: {linha.strip()[:60]}")

with open(RELATORIO, "w", newline="", encoding="utf-8-sig") as f:
    escritor = csv.writer(f)
    escritor.writerow(["arquivo", "linha", "texto"])
    escritor.writerows(resultados)

print(f"\n«{BUSCAR}»: {len(resultados)} ocorrências em {revisados} arquivos revisados. Relatório: {RELATORIO.name}")
if ilegiveis:
    print(f"Não foi possível ler {len(ilegiveis)} (digitalizados ou corrompidos?):", ", ".join(ilegiveis))
