cpf = int(input("CPF (só números): "))

numero = cpf
soma = 0
quantidade = 0

while numero > 0:
    soma = soma + numero % 10      # último dígito
    numero = numero // 10          # tiro esse dígito
    quantidade = quantidade + 1

print(f"O CPF {cpf} tem {quantidade} dígitos e eles somam {soma}.")
print(f"Entra no sorteio (soma múltipla de 3)? {soma % 3 == 0}")
