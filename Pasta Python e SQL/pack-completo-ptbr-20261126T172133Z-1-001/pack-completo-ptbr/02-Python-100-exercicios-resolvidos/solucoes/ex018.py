BR = str.maketrans(",.", ".,")

total = float(input("Total da compra: "))
zona = input("Zona (capital / metropolitana / interior): ").strip().lower()
cupom = input("Cupom (Enter se não tiver): ").strip().upper()

if not cupom:
    print("Sem cupom.")
elif cupom == "FRETEGRATIS":
    print("Cupom aplicado.")
else:
    print(f"O cupom {cupom} não existe e foi ignorado.")

if total >= 200 or cupom == "FRETEGRATIS":
    frete = 0
elif zona == "capital":
    frete = 15
elif zona == "metropolitana":
    frete = 25
else:
    frete = 40

print(f"Frete: R$ {frete:,.2f}".translate(BR))
print(f"Total a pagar: R$ {total + frete:,.2f}".translate(BR))
