# 12-marca-d-agua.py — põe uma marca d'água diagonal e numera em sequência um lote de PDF
from pathlib import Path
import pymupdf

BASE = Path(__file__).parent
PASTA = BASE / "exemplo" / "notas-fiscais"
SAIDA = BASE / "saidas" / "com-marca"

TEXTO = "CÓPIA"            # o que diz a marca d'água ("CONFIDENCIAL", "RASCUNHO", "SEM VALOR FISCAL"…)
PRIMEIRO_NUMERO = 1        # o lote é numerado a partir daqui: Doc. 0001, 0002…
CINZA = (0.55, 0.55, 0.55)  # cor em RGB de 0 a 1 (0,0,0 é preto)


def marcar(origem, destino, texto, numero):
    """Abre um PDF, escreve a marca em cada página e salva no destino."""
    doc = pymupdf.open(origem)
    for indice, pagina in enumerate(doc, start=1):
        largura, altura = pagina.rect.width, pagina.rect.height
        centro = pymupdf.Point(largura / 2, altura / 2)
        # Marca diagonal: calculo a largura do texto para centralizar e giro 45° em volta do centro
        tamanho = pymupdf.get_text_length(texto, fontname="helv", fontsize=72)
        pagina.insert_text(
            pymupdf.Point(centro.x - tamanho / 2, centro.y + 25), texto,
            fontsize=72, fontname="helv", color=CINZA, fill_opacity=0.3,
            morph=(centro, pymupdf.Matrix(45)),
        )
        # Rodapé: número sequencial do lote e página N de M
        rodape = f"Doc. {numero:04d}  ·  pág. {indice}/{len(doc)}"
        pagina.insert_text(pymupdf.Point(largura - 170, altura - 20), rodape, fontsize=9, color=CINZA)
    doc.save(destino)
    doc.close()


if __name__ == "__main__":
    SAIDA.mkdir(parents=True, exist_ok=True)
    arquivos = sorted(PASTA.glob("*.pdf"))
    for numero, arquivo in enumerate(arquivos, start=PRIMEIRO_NUMERO):
        marcar(arquivo, SAIDA / arquivo.name, TEXTO, numero)
        print(f"  Doc. {numero:04d} -> {arquivo.name}")
    print(f"Pronto: {len(arquivos)} PDF com «{TEXTO}» em {SAIDA.name}/")
