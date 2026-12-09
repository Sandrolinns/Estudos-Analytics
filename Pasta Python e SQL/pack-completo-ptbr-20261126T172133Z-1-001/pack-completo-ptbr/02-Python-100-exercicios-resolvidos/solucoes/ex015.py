BR = str.maketrans(",.", ".,")

tipo = input("Fruta ou verdura? ").strip().lower()
dia = input("Dia da semana: ").strip().lower()
quilos = float(input("Quilos: "))
preco_quilo = float(input("Preço por quilo: "))

subtotal = quilos * preco_quilo
desconto = 0

if tipo == "fruta" and dia == "quarta":
    desconto = desconto + 20
if quilos >= 3:
    desconto = desconto + 10

economia = subtotal * desconto / 100
total = subtotal - economia

print(f"Subtotal: R$ {subtotal:,.2f}".translate(BR))
print(f"Desconto: {desconto} % (- R$ {economia:,.2f})".translate(BR))
print(f"Total: R$ {total:,.2f}".translate(BR))
