a = float(input("Barra 1 (cm): "))
b = float(input("Barra 2 (cm): "))
c = float(input("Barra 3 (cm): "))

maior = max(a, b, c)
soma_outras = a + b + c - maior

if a <= 0 or b <= 0 or c <= 0:
    print("Erro: as medidas precisam ser maiores que zero.")
elif maior >= soma_outras:
    print("Com essas barras não se fecha nenhum triângulo.")
    print(f"A mais longa ({maior:g} cm) precisa medir menos que as outras duas juntas ({soma_outras:g} cm).")
else:
    if a == b == c:
        tipo = "equilátero"
    elif a == b or b == c or a == c:
        tipo = "isósceles"
    else:
        tipo = "escaleno"

    catetos = a ** 2 + b ** 2 + c ** 2 - maior ** 2
    retangulo = abs(maior ** 2 - catetos) < 0.001
    perimetro = a + b + c

    print(f"Triângulo {tipo}, perímetro {perimetro:g} cm.")
    if retangulo:
        print("Além disso, é retângulo: o ângulo entre as duas barras curtas é de 90°.")
