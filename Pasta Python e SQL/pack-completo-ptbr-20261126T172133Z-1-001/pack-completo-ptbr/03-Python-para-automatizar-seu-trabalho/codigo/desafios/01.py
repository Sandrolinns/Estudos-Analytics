# desafio-01.py — renomear com registro em renomeados.csv e modo DESFAZER que volta tudo atrás
# (é o renomear.py mais as linhas marcadas com «NOVO»)
from pathlib import Path
from datetime import datetime
import csv            # NOVO
import re
import unicodedata

PASTA = Path(__file__).parent / "exemplo" / "desorganizada"
REGISTRO = Path(__file__).parent / "renomeados.csv"   # NOVO
DESFAZER = False      # NOVO: True = ler o registro e devolver os nomes antigos

REGRAS = [
    (r"^IMG_(\d+)$", r"foto-\1"),
    (r"^scan(\d+)$", r"digitalizacao-\1"),
    (r"^WhatsApp Image (\d{4}-\d{2}-\d{2})$", r"whatsapp-\1"),
]


def limpar(nome):
    for padrao, substituicao in REGRAS:
        if re.match(padrao, nome):
            nome = re.sub(padrao, substituicao, nome)
            break
    nome = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode()
    nome = re.sub(r"\s*\(\d+\)$", "", nome)
    nome = re.sub(r"[^a-zA-Z0-9]+", "-", nome)
    return nome.strip("-").lower()


def nome_novo(arquivo):
    data = datetime.fromtimestamp(arquivo.stat().st_mtime).strftime("%Y-%m-%d")
    return f"{data}_{limpar(arquivo.stem)}{arquivo.suffix.lower()}"


if DESFAZER:                                                        # NOVO: todo este bloco
    with open(REGISTRO, newline="", encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    for linha in linhas:
        (PASTA / linha["novo"]).rename(PASTA / linha["antigo"])
    print(f"{len(linhas)} arquivos voltaram ao nome original")
    REGISTRO.unlink()                                               # o registro já foi usado
    raise SystemExit

mudancas = []
for arquivo in sorted(PASTA.iterdir()):
    if not arquivo.is_file() or re.match(r"^\d{4}-\d{2}-\d{2}_", arquivo.name):
        continue
    base = nome_novo(arquivo)
    novo = arquivo.with_name(base)
    n = 2
    while novo.exists():
        novo = arquivo.with_name(f"{Path(base).stem}-{n}{Path(base).suffix}")
        n += 1
    arquivo.rename(novo)
    mudancas.append({"antigo": arquivo.name, "novo": novo.name})   # NOVO

with open(REGISTRO, "w", newline="", encoding="utf-8") as f:       # NOVO: salva o registro
    escritor = csv.DictWriter(f, fieldnames=["antigo", "novo"])
    escritor.writeheader()
    escritor.writerows(mudancas)
print(f"{len(mudancas)} arquivos renomeados. Registro: {REGISTRO.name}")
