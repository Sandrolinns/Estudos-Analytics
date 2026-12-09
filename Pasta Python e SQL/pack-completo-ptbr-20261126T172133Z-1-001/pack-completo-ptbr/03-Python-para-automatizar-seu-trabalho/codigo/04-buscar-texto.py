# buscar_texto.py — procura um texto em todos os .txt, .csv, .docx e .pdf de uma pasta e das subpastas
from pathlib import Path
import csv
import logging
from docx import Document
from pypdf import PdfReader

PASTA = Path(__file__).parent / "exemplo"
BUSCAR = "12.345.678/0001-95"
RELATORIO = Path(__file__).parent / "resultados.csv"
logging.getLogger("pypdf").setLevel(logging.ERROR)   # para o pypdf não encher a tela de avisos


def ler_texto(arquivo):
    """Devolve o texto do arquivo, seja qual for o formato (vazio se não for um formato com texto)."""
    tipo = arquivo.suffix.lower()
    if tipo in (".txt", ".csv", ".md"):
        try:
            return arquivo.read_text(encoding="utf-8")
        except UnicodeDecodeError:                   # arquivo de um sistema antigo, com acentos em latin-1
            return arquivo.read_text(encoding="latin-1")
    if tipo == ".docx":
        return "\n".join(p.text for p in Document(arquivo).paragraphs)
    if tipo == ".pdf":
        return "\n".join(pagina.extract_text() or "" for pagina in PdfReader(arquivo).pages)
    return ""


resultados = []
revisados = 0
ilegiveis = []
for arquivo in sorted(PASTA.rglob("*")):
    if not arquivo.is_file() or arquivo.name.startswith("~$"):   # ~$ = o Word está com esse arquivo aberto
        continue
    nome = arquivo.relative_to(PASTA).as_posix()                 # "contratos/contrato-1.pdf"
    try:
        texto = ler_texto(arquivo)
    except Exception:                                # corrompido, protegido ou não é o que a extensão diz
        ilegiveis.append(nome)
        continue
    if not texto:
        continue
    revisados += 1
    for numero, linha in enumerate(texto.splitlines(), 1):
        if BUSCAR.lower() in linha.lower():
            resultados.append([nome, numero, linha.strip()])
            print(f"{nome:28} linha {numero}: {linha.strip()[:60]}")

with open(RELATORIO, "w", newline="", encoding="utf-8-sig") as f:   # utf-8-sig: o Excel abre com acentos
    escritor = csv.writer(f)
    escritor.writerow(["arquivo", "linha", "texto"])
    escritor.writerows(resultados)

print(f"\n«{BUSCAR}»: {len(resultados)} ocorrências em {revisados} arquivos revisados. Relatório: {RELATORIO.name}")
if ilegiveis:
    print(f"Não foi possível ler {len(ilegiveis)} (digitalizados ou corrompidos?):", ", ".join(ilegiveis))
