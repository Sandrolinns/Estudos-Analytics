BR = str.maketrans(",.", ".,")   # troca , por . e . por , numa passada só

anterior = 45_210
atual = 45_598
preco_kwh = 0.85        # valor de exemplo; veja o da sua conta
taxa_fixa = 15

consumo = atual - anterior
energia = consumo * preco_kwh
subtotal = energia + taxa_fixa
icms = subtotal * 0.18
total = subtotal + icms

print(f"Consumo do mês: {consumo} kWh")
print(f"Energia: R$ {energia:,.2f}".translate(BR))
print(f"Taxa fixa: R$ {taxa_fixa:,.2f}".translate(BR))
print(f"Subtotal: R$ {subtotal:,.2f}".translate(BR))
print(f"ICMS 18 %: R$ {icms:,.2f}".translate(BR))
print(f"Total a pagar: R$ {total:,.2f}".translate(BR))
