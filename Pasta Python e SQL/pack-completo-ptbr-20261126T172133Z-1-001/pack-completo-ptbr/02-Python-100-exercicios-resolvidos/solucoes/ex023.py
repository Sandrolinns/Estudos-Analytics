BR = str.maketrans(",.", ".,")

deposito = 200
acumulado = 0

for mes in range(1, 13):
    acumulado = acumulado + deposito
    print(f"Mês {mes:>2}: deposita R$ {deposito:>10,.2f} | juntou R$ {acumulado:>12,.2f}".translate(BR))
    deposito = deposito * 1.05

print(f"Total guardado no ano: R$ {acumulado:,.2f}".translate(BR))
