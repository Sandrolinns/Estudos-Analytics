# 10.py — desafio 10: intercalar frente.pdf e verso.pdf (digitalização frente e verso) num PDF só
from pathlib import Path
from pypdf import PdfReader, PdfWriter

BASE = Path(__file__).parent
ORIGINAL = BASE / "saidas" / "notas-fiscais-2026.pdf"   # gerado pelo projeto 10

# 1) Monto os dois arquivos de teste como um scanner simples deixa:
#    frente = páginas ímpares em ordem; verso = páginas pares, de trás para a frente
paginas = PdfReader(ORIGINAL).pages
frente, verso = PdfWriter(), PdfWriter()
for pagina in paginas[0::2]:
    frente.add_page(pagina)
for pagina in reversed(paginas[1::2]):
    verso.add_page(pagina)
frente.write(BASE / "saidas" / "frente.pdf")
verso.write(BASE / "saidas" / "verso.pdf")

# 2) Intercalo: 1 da frente, 1 do verso (que antes eu inverto), e assim por diante
frentes = PdfReader(BASE / "saidas" / "frente.pdf").pages
versos = list(reversed(PdfReader(BASE / "saidas" / "verso.pdf").pages))
writer = PdfWriter()
for par in zip(frentes, versos):          # zip monta pares (frente 1, verso 1), (frente 2, verso 2)…
    writer.add_page(par[0])
    writer.add_page(par[1])
writer.write(BASE / "saidas" / "intercalado.pdf")

# 3) Confiro que ficou na ordem original lendo o número de cada nota fiscal
for numero, pagina in enumerate(PdfReader(BASE / "saidas" / "intercalado.pdf").pages, start=1):
    print(numero, pagina.extract_text().splitlines()[2])
