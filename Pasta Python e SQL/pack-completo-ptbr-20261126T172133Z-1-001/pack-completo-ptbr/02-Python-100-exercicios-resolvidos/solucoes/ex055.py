# (bairro, valor do pedido)
pedidos = [("Pinheiros", 34.00), ("Moema", 24.80), ("Pinheiros", 49.20), ("Perdizes", 31.20),
           ("Moema", 36.40), ("Pinheiros", 21.60), ("Perdizes", 60.00), ("Lapa", 27.60)]

por_bairro = {}
for bairro, valor in pedidos:
    por_bairro.setdefault(bairro, []).append(valor)

print(f"{'Bairro':<11}{'Pedidos':>8}{'Total':>14}{'Média':>14}")
for bairro, valores in sorted(por_bairro.items(), key=lambda par: -sum(par[1])):
    total = f"{sum(valores):_.2f}".replace(".", ",").replace("_", ".")
    media = f"{sum(valores) / len(valores):_.2f}".replace(".", ",").replace("_", ".")
    print(f"{bairro:<11}{len(valores):>8}{'R$ ' + total:>14}{'R$ ' + media:>14}")

melhor = max(por_bairro, key=lambda b: sum(por_bairro[b]))
print(f"Vale reforçar a entrega em {melhor}")
