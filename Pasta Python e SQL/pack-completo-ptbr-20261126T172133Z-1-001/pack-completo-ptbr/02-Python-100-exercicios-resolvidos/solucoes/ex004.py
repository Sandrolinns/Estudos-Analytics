BR = str.maketrans(",.", ".,")

km = float(input("Quilômetros rodados: "))
litros = float(input("Litros abastecidos: "))
preco_litro = float(input("Preço do litro: "))

consumo = km / litros
gasto = litros * preco_litro
custo_km = gasto / km

print(f"Consumo: {consumo:.1f} km por litro".replace(".", ","))
print(f"Você gastou: R$ {gasto:,.2f}".translate(BR))
print(f"Cada quilômetro custou: R$ {custo_km:.2f}".replace(".", ","))
