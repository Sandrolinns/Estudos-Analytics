# [produto, preço unitário, quantidade]  (lista, porque a quantidade pode mudar)
carrinho = [
    ["Café 500 g", 17, 2],
    ["Macarrão 500 g", 5, 0],
    ["Óleo 900 ml", 8, 0],
    ["Arroz 1 kg", 6, 3],
    ["Azeite 500 ml", 24, 1],
]
cupom = "PRIMEIRA10"

sem_estoque = [item[0] for item in carrinho if item[2] == 0]
carrinho = [item for item in carrinho if item[2] > 0]      # lista nova, só com quantidade > 0
print("Sem estoque, retirados:", sem_estoque)

subtotal = 0
for produto, preco, quantidade in carrinho:
    subtotal += preco * quantidade
    linha = f"{preco * quantidade:_.2f}".replace(".", ",").replace("_", ".")
    print(f"  {produto:<14}{quantidade:>2} x {preco:>5}  R$ {linha:>10}")

desconto = min(subtotal * 0.10, 8) if cupom == "PRIMEIRA10" else 0
frete = 0 if subtotal - desconto >= 100 else 6
total = subtotal - desconto + frete

for rotulo, valor in [("Subtotal", subtotal), ("Cupom " + cupom, -desconto),
                      ("Frete", frete), ("TOTAL", total)]:
    texto = f"{valor:_.2f}".replace(".", ",").replace("_", ".")
    print(f"{rotulo + ':':<28}R$ {texto:>10}")
