total = 1_730
pago = 2_000
troco = pago - total

de_200 = troco // 200
resto = troco % 200
de_100 = resto // 100
resto = resto % 100
de_50 = resto // 50
resto = resto % 50
de_10 = resto // 10

print(f"Total: R$ {total:,} | Pagou com: R$ {pago:,}".replace(",", "."))
print(f"Troco: R$ {troco:,}".replace(",", "."))
print(f"Notas de R$ 200: {de_200}")
print(f"Notas de R$ 100: {de_100}")
print(f"Notas de R$ 50: {de_50}")
print(f"Notas de R$ 10: {de_10}")
