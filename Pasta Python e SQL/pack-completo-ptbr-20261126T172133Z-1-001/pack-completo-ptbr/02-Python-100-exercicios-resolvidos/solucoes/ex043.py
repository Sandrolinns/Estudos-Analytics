# (produto, preço unitário, quantidade)
compra = [
    ("Parafuso 8 mm", 2, 50),
    ("Bucha Fischer 8 mm", 1, 50),
    ("Broca de vídea 8 mm", 23, 1),
    ("Fita isolante", 9, 2),
]

total = 0
for produto, preco, quantidade in compra:
    subtotal = preco * quantidade
    total += subtotal
    texto = f"{subtotal:_.2f}".replace(".", ",").replace("_", ".")
    print(f"{produto:<22}{quantidade:>4} x {preco:>5}  R$ {texto:>10}")

texto_total = f"{total:_.2f}".replace(".", ",").replace("_", ".")
print("-" * 47)
print(f"{'TOTAL':<22}{'':>14}R$ {texto_total:>10}")
print(f"Itens diferentes: {len(compra)}, unidades: {sum(q for _, _, q in compra)}")
