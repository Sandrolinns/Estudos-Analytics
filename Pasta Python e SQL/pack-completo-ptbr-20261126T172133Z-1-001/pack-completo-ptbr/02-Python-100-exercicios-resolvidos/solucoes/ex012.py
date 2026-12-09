SALDO_MINIMO = -10        # saldo negativo máximo (exemplo)

saldo = float(input("Saldo atual: "))
passagem = float(input("Preço da passagem: "))

novo_saldo = saldo - passagem

if novo_saldo >= 0:
    print(f"Pode viajar. Sobram R$ {novo_saldo:.2f}".replace(".", ","))
elif novo_saldo >= SALDO_MINIMO:
    print(f"Pode viajar com saldo negativo: R$ {novo_saldo:.2f}".replace(".", ","))
    print("Recarregue o cartão antes da próxima viagem.")
else:
    faltam = SALDO_MINIMO - novo_saldo
    print(f"Não dá para viajar. Faltam R$ {faltam:.2f}".replace(".", ","))
