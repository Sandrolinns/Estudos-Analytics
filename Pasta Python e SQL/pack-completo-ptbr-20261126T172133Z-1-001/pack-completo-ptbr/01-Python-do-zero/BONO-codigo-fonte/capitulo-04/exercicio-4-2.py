# Capítulo 4 — Solução do exercício 4.2

# Exercício 4.2 — pares de 2 a 20 e a soma
soma = 0
for numero in range(2, 21, 2):
    print(numero, end=" ")
    soma += numero
print()
print("Soma dos pares:", soma)
