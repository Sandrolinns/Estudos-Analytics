# logica.py — regras da lista: sem input() nem print()


def adicionar(itens, item):
    """Adiciona o produto se ele não estava. Devolve True se adicionou."""
    if item in itens:
        return False
    itens.append(item)
    return True


def remover(itens, item):
    if item not in itens:
        return False
    itens.remove(item)
    return True


def ordenados(itens):
    return sorted(itens)
