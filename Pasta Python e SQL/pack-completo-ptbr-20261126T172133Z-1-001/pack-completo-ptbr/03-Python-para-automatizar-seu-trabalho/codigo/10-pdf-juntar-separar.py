# 10-pdf-juntar-separar.py — miniferramenta de terminal para juntar, separar, extrair e girar PDF
import sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter

BASE = Path(__file__).parent          # os caminhos que você digitar são procurados a partir daqui


def salvar(writer, saida):
    """Cria a pasta de destino se precisar e grava o PDF."""
    saida.parent.mkdir(parents=True, exist_ok=True)
    writer.write(saida)


def juntar(pasta, saida):
    """Junta todos os PDF de uma pasta (em ordem alfabética) num arquivo só."""
    arquivos = sorted(pasta.glob("*.pdf"))
    writer = PdfWriter()
    for arquivo in arquivos:
        writer.append(PdfReader(arquivo))      # acrescenta todas as páginas do arquivo
        print(f"  + {arquivo.name}")
    salvar(writer, saida)
    print(f"Pronto: {saida.name} ({len(arquivos)} arquivos, {len(writer.pages)} páginas)")


def separar(pdf, pasta_saida):
    """Salva cada página como um PDF separado: pagina-01.pdf, pagina-02.pdf…"""
    reader = PdfReader(pdf)
    pasta_saida.mkdir(parents=True, exist_ok=True)
    for numero, pagina in enumerate(reader.pages, start=1):
        writer = PdfWriter()
        writer.add_page(pagina)
        writer.write(pasta_saida / f"pagina-{numero:02d}.pdf")
    print(f"Pronto: {len(reader.pages)} páginas em {pasta_saida.name}/")


def extrair(pdf, paginas, saida):
    """Tira só as páginas que você pedir. Escritas como na impressora: '1-3,7'."""
    reader = PdfReader(pdf)
    writer = PdfWriter()
    for trecho in paginas.split(","):
        de, _, ate = trecho.partition("-")
        ate = ate or de                        # "7" equivale a "7-7"
        for numero in range(int(de), int(ate) + 1):
            writer.add_page(reader.pages[numero - 1])   # o pypdf conta a partir de 0
    salvar(writer, saida)
    print(f"Pronto: {saida.name} ({len(writer.pages)} páginas)")


def girar(pdf, graus, saida):
    """Gira todas as páginas (90, 180 ou 270 graus, no sentido horário)."""
    reader = PdfReader(pdf)
    writer = PdfWriter()
    for pagina in reader.pages:
        writer.add_page(pagina.rotate(int(graus)))
    salvar(writer, saida)
    print(f"Pronto: {saida.name} girado {graus}°")


USO = """Uso:
  python 10-pdf-juntar-separar.py juntar   PASTA          SAIDA.pdf
  python 10-pdf-juntar-separar.py separar  ARQUIVO.pdf    PASTA_SAIDA
  python 10-pdf-juntar-separar.py extrair  ARQUIVO.pdf    PAGINAS   SAIDA.pdf   (ex.: 1-3,7)
  python 10-pdf-juntar-separar.py girar    ARQUIVO.pdf    GRAUS     SAIDA.pdf   (90, 180, 270)"""

if __name__ == "__main__":
    acao, dados = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if acao == "juntar" and len(dados) == 2:
        juntar(BASE / dados[0], BASE / dados[1])
    elif acao == "separar" and len(dados) == 2:
        separar(BASE / dados[0], BASE / dados[1])
    elif acao == "extrair" and len(dados) == 3:
        extrair(BASE / dados[0], dados[1], BASE / dados[2])
    elif acao == "girar" and len(dados) == 3:
        girar(BASE / dados[0], dados[1], BASE / dados[2])
    else:
        print(USO)
