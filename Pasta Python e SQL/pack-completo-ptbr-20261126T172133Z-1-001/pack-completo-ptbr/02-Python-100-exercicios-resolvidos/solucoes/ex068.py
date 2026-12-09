def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def adicionar(item, preco, pedido=None):
    """Adiciona um item ao pedido; se nenhum for passado, abre um novo."""
    if pedido is None:
        pedido = []
    pedido.append((item, preco))
    return pedido


def total(pedido):
    soma = 0
    for item, preco in pedido:
        soma = soma + preco
    return soma

mesa_3 = adicionar("Feijoada individual", 39.90)
adicionar("Porção de fritas", 18.00, mesa_3)
adicionar("Refrigerante lata", 6.50, mesa_3)

mesa_7 = adicionar("Porção de pastéis", 29.90)
adicionar("Cerveja", 12.90, mesa_7)

print(f"Mesa 3: {len(mesa_3)} itens, {reais(total(mesa_3))}")
print(f"Mesa 7: {len(mesa_7)} itens, {reais(total(mesa_7))}")
print("Compartilham a lista?", mesa_3 is mesa_7)
