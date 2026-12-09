cartoes = ["4509 7912 3456 7821", "5287 1130 9988 0412", "3712 345678 90125"]
validades = ["09/28", "03/27", "11/29"]

for i in range(len(cartoes)):
    numero = cartoes[i].replace(" ", "")      # tiro os espaços
    if numero.startswith("4"):
        bandeira = "Visa"
    elif numero.startswith("5"):
        bandeira = "Mastercard"
    elif numero.startswith("3"):
        bandeira = "American Express"
    else:
        bandeira = "Desconhecida"
    ultimos = numero[-4:]
    ocultos = "*" * (len(numero) - 4)
    validade = validades[i]
    print(f"{bandeira}: {ocultos}{ultimos} (validade {validade[:2]}/20{validade[3:]})")
