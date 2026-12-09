BR = str.maketrans(",.", ".,")
MENSALIDADE_BASE = 80   # mensal, sócio titular (exemplo)

categoria = input("Categoria (titular / juvenil / aposentado): ").strip().lower()
plano = input("Plano (mensal / trimestral / anual): ").strip().lower()
atraso = int(input("Dias de atraso no pagamento: "))

# 1) Mensalidade conforme a categoria
if categoria == "juvenil":
    mensalidade = MENSALIDADE_BASE * 0.5
elif categoria == "aposentado":
    mensalidade = MENSALIDADE_BASE * 0.7
else:
    mensalidade = MENSALIDADE_BASE

# 2) Meses e desconto conforme o plano
if plano == "trimestral":
    meses = 3
    desconto = 0.05
elif plano == "anual":
    meses = 12
    desconto = 0.15
else:
    meses = 1
    desconto = 0

valor = mensalidade * meses * (1 - desconto)

# 3) Multa por atraso
if atraso > 30:
    multa = valor * 0.10
elif atraso > 10:
    multa = valor * 0.05
else:
    multa = 0

total = valor + multa

print(f"Mensalidade {categoria}: R$ {mensalidade:,.2f} por mês".translate(BR))
print(f"Plano {plano}: {meses} mês(es), {desconto * 100:.0f} % de desconto")
print(f"Valor: R$ {valor:,.2f}".translate(BR))
print(f"Multa por {atraso} dias de atraso: R$ {multa:,.2f}".translate(BR))
print(f"Total: R$ {total:,.2f}".translate(BR))
