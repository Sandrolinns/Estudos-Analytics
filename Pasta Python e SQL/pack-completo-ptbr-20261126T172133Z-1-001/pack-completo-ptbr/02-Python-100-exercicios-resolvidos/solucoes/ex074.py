leituras = ["4.0", "3.5", "erro", "", "5.1", "4,2", "6.0", "3.8"]

validas = []
descartadas = 0
for texto in leituras:
    try:
        validas.append(float(texto))
    except ValueError:
        descartadas += 1
        print(f"Leitura ignorada: {texto!r}")

media = sum(validas) / len(validas)
print(f"Leituras válidas: {len(validas)}, descartadas: {descartadas}")
print(f"Média: {media:.1f} °C")
fora_da_faixa = [t for t in validas if not 2 <= t <= 8]
if fora_da_faixa:
    print(f"Alerta: {len(fora_da_faixa)} leitura(s) fora de 2-8 °C")
else:
    print("Cadeia de frio OK")
