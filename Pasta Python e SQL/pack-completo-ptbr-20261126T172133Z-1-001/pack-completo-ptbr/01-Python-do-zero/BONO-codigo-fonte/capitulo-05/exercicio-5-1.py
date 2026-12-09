# Capítulo 5 — Solução do exercício 5.1

frase = input("Digite uma frase: ")

vogais = 0
for letra in frase.lower():           # percorremos letra por letra, em minúscula
    if letra in "aeiouáéíóúâêôãõà":   # é alguma destas?
        vogais += 1

print(f"A frase tem {vogais} vogais.")
