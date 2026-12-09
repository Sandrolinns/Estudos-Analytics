BR = str.maketrans(",.", ".,")

codigo = input("Código de barras: ").strip()

if len(codigo) != 44 or not codigo.isdigit():
    print("O código de barras de um boleto tem exatamente 44 dígitos.")
else:
    banco = codigo[0:3]
    moeda = codigo[3]
    verificador = codigo[4]
    fator = codigo[5:9]
    valor = int(codigo[9:19]) / 100
    campo_livre = codigo[19:44]

    if banco == "001":
        nome_banco = "Banco do Brasil"
    elif banco == "104":
        nome_banco = "Caixa"
    elif banco == "237":
        nome_banco = "Bradesco"
    elif banco == "341":
        nome_banco = "Itaú"
    else:
        nome_banco = "outro banco"

    print(f"Banco: {banco} ({nome_banco})")
    print(f"Moeda: {moeda}")
    print(f"Dígito verificador: {verificador}")
    print(f"Fator de vencimento: {fator}")
    print(f"Valor: R$ {valor:,.2f}".translate(BR))
    print(f"Campo livre: {campo_livre} (termina em {campo_livre[-4:]})")
