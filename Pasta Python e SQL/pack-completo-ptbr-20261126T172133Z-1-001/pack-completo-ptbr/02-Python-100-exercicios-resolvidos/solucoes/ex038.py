cpf = input("CPF (só números): ")
senha = input("Senha nova: ")

maiusculas = 0
minusculas = 0
numeros = 0
repetidos = False
for i in range(len(senha)):
    letra = senha[i]
    if letra.isupper():
        maiusculas = maiusculas + 1
    elif letra.islower():
        minusculas = minusculas + 1
    elif letra.isdigit():
        numeros = numeros + 1
    if i >= 2 and letra == senha[i - 1] == senha[i - 2]:
        repetidos = True

print("Revisão da senha:")
problemas = 0
if len(senha) < 8:
    print("  - tem menos de 8 caracteres")
    problemas = problemas + 1
if maiusculas == 0 or minusculas == 0 or numeros == 0:
    print("  - precisa de pelo menos uma maiúscula, uma minúscula e um número")
    problemas = problemas + 1
if repetidos:
    print("  - tem três caracteres iguais seguidos")
    problemas = problemas + 1
if cpf[-4:] in senha:
    print("  - contém os 4 últimos dígitos do CPF")
    problemas = problemas + 1

if problemas == 0:
    print("Senha aceita.")
else:
    print(f"Senha recusada: {problemas} problema(s).")
