BR = str.maketrans(",.", ".,")

total = float(input("Total da conta: "))
pessoas = int(input("Quantas pessoas? "))

servico = total * 0.10
com_servico = total + servico
cada_um = com_servico / pessoas

print(f"Serviço (10 %): R$ {servico:,.2f}".translate(BR))
print(f"Total com serviço: R$ {com_servico:,.2f}".translate(BR))
print(f"Cada um paga: R$ {cada_um:,.2f}".translate(BR))
