# 14-word-para-pdf.py — converte todos os .docx de uma pasta para PDF usando o LibreOffice (grátis, sem abrir o Word)
import shutil
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).parent
ENTRADA = BASE / "saidas" / "cartas"        # as cartas que o projeto 13 gerou
SAIDA = BASE / "saidas" / "cartas-pdf"

# Onde o LibreOffice costuma ficar. Se você instalou em outro lugar, acrescente o caminho aqui.
CANDIDATOS = [
    "soffice",                                                   # se estiver no PATH (Linux, ou Windows/Mac configurado)
    r"C:\Program Files\LibreOffice\program\soffice.exe",         # Windows
    "/Applications/LibreOffice.app/Contents/MacOS/soffice",      # Mac
]


def buscar_libreoffice():
    """Devolve o caminho do executável do LibreOffice, ou None se não estiver instalado."""
    for candidato in CANDIDATOS:
        encontrado = shutil.which(candidato)          # procura no PATH
        if encontrado:
            return encontrado
        if Path(candidato).exists():                  # ou no caminho fixo
            return candidato
    return None


if __name__ == "__main__":
    soffice = buscar_libreoffice()
    if soffice is None:
        print("Não encontrei o LibreOffice. Instale grátis em libreoffice.org ou acrescente o caminho em CANDIDATOS.")
        sys.exit(1)
    arquivos = sorted(ENTRADA.glob("*.docx"))
    if not arquivos:
        print(f"Não há .docx em {ENTRADA}")
        sys.exit(1)
    SAIDA.mkdir(parents=True, exist_ok=True)
    # Uma chamada só converte todos os arquivos: abrir o LibreOffice leva alguns segundos, melhor uma vez do que 80
    comando = [soffice, "--headless", "--convert-to", "pdf", "--outdir", str(SAIDA), *map(str, arquivos)]
    resultado = subprocess.run(comando, capture_output=True, text=True)
    convertidos = 0
    for arquivo in arquivos:
        pdf = SAIDA / arquivo.with_suffix(".pdf").name
        if pdf.exists():
            convertidos += 1
            print(f"  ✓ {pdf.name}")
        else:
            print(f"  ! {arquivo.name}: o PDF não foi gerado")
    if resultado.returncode != 0:
        print("O LibreOffice avisou:", resultado.stderr.strip()[:300])
    print(f"Pronto: {convertidos} de {len(arquivos)} convertidos em {SAIDA.name}/")
