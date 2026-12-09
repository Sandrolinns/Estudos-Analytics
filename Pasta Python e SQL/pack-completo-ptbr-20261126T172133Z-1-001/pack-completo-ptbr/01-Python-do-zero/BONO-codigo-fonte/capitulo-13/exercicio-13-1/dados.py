# dados.py — ler e escrever compras.txt
ARQUIVO = "compras.txt"


def carregar():
    try:
        with open(ARQUIVO, encoding="utf-8") as arquivo:
            return arquivo.read().splitlines()
    except FileNotFoundError:
        return []


def salvar(itens):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        arquivo.write("\n".join(itens))
