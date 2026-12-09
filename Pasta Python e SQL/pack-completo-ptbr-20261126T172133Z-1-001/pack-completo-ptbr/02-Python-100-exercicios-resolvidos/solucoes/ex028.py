anterior = int(input("Leitura inicial: "))
consumo_total = 0
meses = 0

while True:
    leitura = int(input("Leitura do mês (-1 para terminar): "))
    if leitura == -1:
        break
    if leitura < anterior:
        print(f"  Leitura inválida ({leitura} < {anterior}), ignorada.")
        continue
    consumo_total = consumo_total + (leitura - anterior)
    anterior = leitura
    meses = meses + 1

print(f"Meses válidos: {meses}")
print(f"Consumo total: {consumo_total} m³")
print(f"Média mensal: {consumo_total / meses:.1f} m³".replace(".", ","))
