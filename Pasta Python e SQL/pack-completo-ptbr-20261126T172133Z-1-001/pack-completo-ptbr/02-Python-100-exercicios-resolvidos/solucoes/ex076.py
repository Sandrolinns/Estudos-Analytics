class EstoqueInsuficiente(Exception):
    pass

estoque = {"parafuso 6 mm": 500, "bucha fischer": 120, "lixa 120": 8}

def vender(produto, quantidade):
    disponivel = estoque[produto]
    if quantidade > disponivel:
        raise EstoqueInsuficiente(f"faltam {quantidade - disponivel} de {produto}")
    estoque[produto] = disponivel - quantidade
    return estoque[produto]

pedidos = [("parafuso 6 mm", 200), ("lixa 120", 10), ("bucha fischer", 120),
           ("lixa 120", 8), ("parafuso 6 mm", 350)]
for produto, quantidade in pedidos:
    try:
        restam = vender(produto, quantidade)
        print(f"Vendidos {quantidade} de {produto}, restam {restam}")
    except EstoqueInsuficiente as erro:
        print(f"Pedido recusado: {erro}")

print("Estoque final:", estoque)
