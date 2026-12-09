def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

precos = {"MAC": 7.20, "BAN": 8.80, "TOM": 11.60, "BAT": 3.80, "CEN": 4.40}

codigos = input("Códigos (separados por espaço): ").upper().split()
total = 0
for codigo in codigos:
    try:
        preco = precos[codigo]
    except KeyError:
        print(f"  {codigo}: esse código não existe, pulando")
        continue
    print(f"  {codigo}: {reais(preco)} o quilo")
    total += preco

print(f"Um quilo de cada: {reais(total)}")
