# 12.py — desafio 12: numerar as folhas de um lote (Fls. 1, Fls. 2… em sequência por todos os PDF) e juntar em processo.pdf
from pathlib import Path
import pymupdf

BASE = Path(__file__).parent
PASTA = BASE / "exemplo" / "notas-fiscais"
SAIDA = BASE / "saidas" / "processo.pdf"

processo = pymupdf.open()                     # PDF vazio onde vou somando tudo
folha = 0
for arquivo in sorted(PASTA.glob("*.pdf")):
    doc = pymupdf.open(arquivo)
    for pagina in doc:
        folha += 1                            # o contador não recomeça a cada arquivo
        canto = pymupdf.Point(pagina.rect.width - 80, 30)
        pagina.insert_text(canto, f"Fls. {folha}", fontsize=11, fontname="hebo", color=(0, 0, 0))
    processo.insert_pdf(doc)                  # acrescenta todas as páginas já numeradas
    print(f"  {arquivo.name}: fls. {folha - len(doc) + 1} a {folha}")
    doc.close()
SAIDA.parent.mkdir(exist_ok=True)
processo.save(SAIDA)
print(f"Pronto: {SAIDA.name} ({folha} folhas)")
