BR = str.maketrans(",.", ".,")
JORNADA = 220          # horas normais por mês

horas = int(input("Horas trabalhadas no mês: "))
valor_hora = float(input("Valor da hora: "))

normais = min(horas, JORNADA)
extras = max(horas - JORNADA, 0)
pagamento_normal = normais * valor_hora
pagamento_extra = extras * valor_hora * 1.5
bruto = pagamento_normal + pagamento_extra
inss = bruto * 0.11
liquido = bruto - inss

print(f"Horas normais: {normais} -> R$ {pagamento_normal:,.2f}".translate(BR))
print(f"Horas extras: {extras} -> R$ {pagamento_extra:,.2f}".translate(BR))
print(f"Bruto: R$ {bruto:,.2f}".translate(BR))
print(f"INSS 11 %: - R$ {inss:,.2f}".translate(BR))
print(f"Líquido a receber: R$ {liquido:,.2f}".translate(BR))
