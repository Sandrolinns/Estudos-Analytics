# 14.py — desafio 14: converte para PDF só os .docx que não têm PDF ou cujo PDF é mais antigo que o Word
# (copie para a pasta dos scripts, ao lado de 14-word-para-pdf.py, e rode de lá)
import subprocess
import sys
from pathlib import Path
from importlib import import_module

BASE = Path(__file__).parent
sys.path.insert(0, str(BASE))
buscar_libreoffice = import_module("14-word-para-pdf").buscar_libreoffice   # reaproveitamos a função do projeto

ENTRADA = BASE / "saidas" / "cartas"
SAIDA = BASE / "saidas" / "cartas-pdf"

soffice = buscar_libreoffice()
if soffice is None:
    sys.exit("Não encontrei o LibreOffice.")
SAIDA.mkdir(parents=True, exist_ok=True)
pendentes, pulados = [], 0
for docx in sorted(ENTRADA.glob("*.docx")):
    pdf = SAIDA / docx.with_suffix(".pdf").name
    if pdf.exists() and pdf.stat().st_mtime >= docx.stat().st_mtime:   # o PDF já existe e é posterior ao Word
        pulados += 1
    else:
        pendentes.append(str(docx))
if pendentes:
    subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(SAIDA), *pendentes],
                   capture_output=True, text=True)
print(f"Pronto: {len(pendentes)} convertidos, {pulados} já estavam em dia.")
