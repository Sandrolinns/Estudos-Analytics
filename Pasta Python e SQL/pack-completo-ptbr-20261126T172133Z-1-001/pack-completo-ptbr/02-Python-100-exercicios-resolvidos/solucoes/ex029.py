linhas = int(input("Altura do losango (linhas da metade de cima): "))

# Metade de cima: de 1 até linhas asteriscos, centralizados
for linha in range(1, linhas + 1):
    for _ in range(linhas - linha):     # espaços à esquerda
        print(" ", end="")
    for _ in range(2 * linha - 1):      # asteriscos
        print("*", end="")
    print()                             # quebra de linha

# Metade de baixo: de linhas-1 até 1, invertida
for linha in range(linhas - 1, 0, -1):
    for _ in range(linhas - linha):
        print(" ", end="")
    for _ in range(2 * linha - 1):
        print("*", end="")
    print()
