BR = str.maketrans(",.", ".,")

total = 0
quantidade = 0

while True:
    preco = float(input("Preço (0 para terminar): "))
    if preco == 0:
        break
    total = total + preco
    quantidade = quantidade + 1

print(f"Produtos: {quantidade}")
print(f"Total: R$ {total:,.2f}".translate(BR))
