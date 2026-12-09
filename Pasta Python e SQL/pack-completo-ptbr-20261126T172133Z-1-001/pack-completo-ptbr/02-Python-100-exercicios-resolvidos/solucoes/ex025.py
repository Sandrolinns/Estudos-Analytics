BR = str.maketrans(",.", ".,")

divida = 2_400
parcela = 500
juros = 0.02            # 2 % ao mês sobre o saldo
mes = 0

print(f"Dívida inicial: R$ {divida:,.2f}".translate(BR))
while divida > 0:
    mes = mes + 1
    divida = divida * (1 + juros)        # primeiro entram os juros
    pagamento = min(parcela, divida)     # a última parcela pode ser menor
    divida = divida - pagamento
    pagamento_txt = f"{pagamento:,.2f}".translate(BR)
    divida_txt = f"{divida:,.2f}".translate(BR)
    print(f"Parcela {mes}: você paga R$ {pagamento_txt}, faltam R$ {divida_txt}")

print(f"Você quitou a dívida em {mes} parcelas.")
