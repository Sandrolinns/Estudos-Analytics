def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

class Item:
    def __init__(self, nome, preco, quantidade=1):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def subtotal(self):
        return self.preco * self.quantidade

    def __str__(self):
        return f"  {self.quantidade} x {self.nome:<22}{reais(self.subtotal()):>13}"

class Pedido:
    def __init__(self, cliente, entrega=6):
        self.cliente = cliente
        self.entrega = entrega
        self.itens = []

    def adicionar(self, item):
        self.itens.append(item)

    def total(self):
        return sum(item.subtotal() for item in self.itens) + self.entrega

    def __str__(self):
        linhas = [f"Pedido da {self.cliente}"] + [str(item) for item in self.itens]
        linhas.append(f"  Entrega{reais(self.entrega):>32}")
        linhas.append(f"  TOTAL{reais(self.total()):>34}")
        return "\n".join(linhas)

pedido = Pedido("Família Ribeiro")
pedido.adicionar(Item("Coxinhas (dúzia)", 56))
pedido.adicionar(Item("Pizza de mussarela", 46, 2))
pedido.adicionar(Item("Refrigerante 2 L", 12.80, 2))
print(pedido)
