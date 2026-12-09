cpf = input("CPF (com pontos e traço): ")

digitos = cpf.replace(".", "").replace("-", "")   # "52998224725"
base = digitos[:9]                                # os 9 primeiros
verificadores = digitos[9:]                       # os 2 últimos

# 1º dígito: pesos 10 9 8 7 6 5 4 3 2 sobre a base
soma1 = (int(base[0]) * 10 + int(base[1]) * 9 + int(base[2]) * 8
         + int(base[3]) * 7 + int(base[4]) * 6 + int(base[5]) * 5
         + int(base[6]) * 4 + int(base[7]) * 3 + int(base[8]) * 2)
resto1 = soma1 % 11
dig1 = (11 - resto1) % 11 % 10                    # resto 0 ou 1 -> 0

# 2º dígito: pesos 11 10 9 8 7 6 5 4 3 2 sobre a base + o 1º dígito
soma2 = (int(base[0]) * 11 + int(base[1]) * 10 + int(base[2]) * 9
         + int(base[3]) * 8 + int(base[4]) * 7 + int(base[5]) * 6
         + int(base[6]) * 5 + int(base[7]) * 4 + int(base[8]) * 3
         + dig1 * 2)
resto2 = soma2 % 11
dig2 = (11 - resto2) % 11 % 10

calculados = f"{dig1}{dig2}"
print(f"Soma do 1º dígito: {soma1} | resto: {resto1} | dígito: {dig1}")
print(f"Soma do 2º dígito: {soma2} | resto: {resto2} | dígito: {dig2}")
print(f"Dígitos calculados: {calculados} | Dígitos do CPF: {verificadores}")
print(f"É válido? {calculados == verificadores}")
