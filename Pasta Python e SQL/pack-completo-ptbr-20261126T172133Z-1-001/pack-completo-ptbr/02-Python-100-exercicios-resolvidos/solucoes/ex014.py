cpf = input("CPF (só números): ")

ultimo = int(cpf[-1])

if ultimo % 2 == 0:
    dias = "segundas, quartas e sextas"
else:
    dias = "terças e quintas"

print(f"CPF terminado em {ultimo}: seu atendimento é às {dias}.")
