PRECO_CENTO = 120

print("Centos   Preço")
for centos in range(1, 11):
    preco = centos * PRECO_CENTO
    print(f"{centos:>6}   R$ {preco:>9,}".replace(",", "."))
