# Capítulo 5 — Solução do exercício 5.2

frase = input("Digite uma frase: ")

# ficamos só com as letras, em minúscula
limpa = ""
for caractere in frase.lower():
    if caractere != " ":
        limpa += caractere          # montamos uma string nova, letra por letra

if limpa == limpa[::-1]:            # é igual ao contrário dela?
    print("É palíndromo")
else:
    print("Não é palíndromo")
