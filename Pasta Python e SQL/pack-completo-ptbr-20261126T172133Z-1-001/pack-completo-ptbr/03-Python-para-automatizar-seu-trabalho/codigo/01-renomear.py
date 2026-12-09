# renomear.py — renomeia todos os arquivos de uma pasta como AAAA-MM-DD_nome-limpo.ext
from pathlib import Path
from datetime import datetime
import re
import unicodedata

PASTA = Path(__file__).parent / "exemplo" / "desorganizada"
SIMULAR = True   # True: só mostra o que faria. False: renomeia de verdade

# Regras para os nomes que os aparelhos inventam: (padrão, substituição)
# \1 mantém o número que os parênteses do padrão capturaram
REGRAS = [
    (r"^IMG_(\d+)$", r"foto-\1"),
    (r"^scan(\d+)$", r"digitalizacao-\1"),
    (r"^WhatsApp Image (\d{4}-\d{2}-\d{2})$", r"whatsapp-\1"),
]


def limpar(nome):
    """'Orçamento final (1)' -> 'orcamento-final'"""
    for padrao, substituicao in REGRAS:
        if re.match(padrao, nome):
            nome = re.sub(padrao, substituicao, nome)
            break
    nome = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode()  # tira acentos e ç
    nome = re.sub(r"\s*\(\d+\)$", "", nome)      # tira " (1)", " (2)" do final
    nome = re.sub(r"[^a-zA-Z0-9]+", "-", nome)   # tudo o que não é letra ou número -> hífen
    return nome.strip("-").lower()


def nome_novo(arquivo):
    data = datetime.fromtimestamp(arquivo.stat().st_mtime).strftime("%Y-%m-%d")
    return f"{data}_{limpar(arquivo.stem)}{arquivo.suffix.lower()}"


renomeados = 0
for arquivo in sorted(PASTA.iterdir()):
    if not arquivo.is_file() or re.match(r"^\d{4}-\d{2}-\d{2}_", arquivo.name):
        continue                                 # pastas e arquivos que já têm a data na frente
    base = nome_novo(arquivo)
    novo = arquivo.with_name(base)
    n = 2
    while novo.exists():                         # já existe outro com esse nome: acrescenta -2, -3...
        novo = arquivo.with_name(f"{Path(base).stem}-{n}{Path(base).suffix}")
        n += 1
    print(f"{arquivo.name:32} -> {novo.name}")
    if not SIMULAR:
        arquivo.rename(novo)
    renomeados += 1

modo = "para renomear (simulação: nada mudou ainda)" if SIMULAR else "renomeados"
print(f"\n{renomeados} arquivos {modo}")
