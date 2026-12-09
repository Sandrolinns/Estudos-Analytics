peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))

imc = peso / altura ** 2

if imc < 18.5:
    categoria = "abaixo do peso"
elif imc < 25:
    categoria = "peso normal"
elif imc < 30:
    categoria = "sobrepeso"
else:
    categoria = "obesidade"

print(f"IMC: {imc:.1f}".replace(".", ","))
print(f"Categoria: {categoria}")
