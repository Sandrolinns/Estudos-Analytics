BR = str.maketrans(",.", ".,")

servico = float(input("Valor do serviço sem imposto: "))

iss = servico * 0.05
com_iss = servico + iss
desconto = com_iss * 0.10
pix = com_iss - desconto

print(f"Serviço: R$ {servico:,.2f}".translate(BR))
print(f"ISS 5 %: R$ {iss:,.2f}".translate(BR))
print(f"Total no cartão: R$ {com_iss:,.2f}".translate(BR))
print(f"Desconto Pix 10 %: - R$ {desconto:,.2f}".translate(BR))
print(f"Total no Pix: R$ {pix:,.2f}".translate(BR))
