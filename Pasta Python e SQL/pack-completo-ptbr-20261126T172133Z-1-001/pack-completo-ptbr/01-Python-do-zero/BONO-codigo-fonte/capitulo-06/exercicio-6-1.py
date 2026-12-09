# Capítulo 6 — Solução do exercício 6.1

temperaturas = [24.5, 27.0, 31.2, 29.8, 22.1, 25.6, 30.4]
dias = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]

maxima = max(temperaturas)
minima = min(temperaturas)
media = sum(temperaturas) / len(temperaturas)

# index() dá a posição da máxima; com ela buscamos o dia
print(f"Máxima: {maxima} °C ({dias[temperaturas.index(maxima)]})")
print(f"Mínima: {minima} °C ({dias[temperaturas.index(minima)]})")
print(f"Média:  {media:.1f} °C")

acima_da_media = []
for i in range(len(temperaturas)):        # aqui o índice é necessário
    if temperaturas[i] > media:           # para olhar as duas listas
        acima_da_media.append(dias[i])

print(f"Dias acima da média: {', '.join(acima_da_media)}")
