BR = str.maketrans(",.", ".,")
RENDIMENTO = 10         # m² por litro e por demão
GALAO_LITROS = 3.6
PRECO_GALAO = 119.90    # preço de exemplo

comprimento = float(input("Comprimento do quarto (m): "))
largura = float(input("Largura do quarto (m): "))
altura = float(input("Altura (m): "))
aberturas = float(input("Área de portas e janelas (m²): "))
demaos = int(input("Quantidade de demãos: "))

paredes = 2 * (comprimento + largura) * altura - aberturas
litros = paredes * demaos / RENDIMENTO
galoes = -(-litros // GALAO_LITROS)     # divisão "para cima" sem math
galoes = int(galoes)
custo = galoes * PRECO_GALAO
sobra = galoes * GALAO_LITROS - litros

print(f"Área a pintar: {paredes:.2f} m²".replace(".", ","))
print(f"Tinta necessária: {litros:.2f} L ({demaos} demãos)".replace(".", ","))
print(f"Galões de {GALAO_LITROS} L para comprar: {galoes}".replace(".", ","))
print(f"Vão sobrar: {sobra:.2f} L".replace(".", ","))
print(f"Custo da tinta: R$ {custo:,.2f}".translate(BR))
