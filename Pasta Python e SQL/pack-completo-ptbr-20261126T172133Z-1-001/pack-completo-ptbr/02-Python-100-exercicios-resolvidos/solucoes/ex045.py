salarios = [3_400, 3_680, 3_120, 13_600, 3_600, 3_440, 3_240]

ordenados = sorted(salarios)          # cópia ordenada, a original fica igual
n = len(ordenados)
if n % 2 == 1:
    mediana = ordenados[n // 2]
else:
    mediana = (ordenados[n // 2 - 1] + ordenados[n // 2]) / 2
media = sum(salarios) / n

texto_med = f"{mediana:_.2f}".replace(".", ",").replace("_", ".")
texto_media = f"{media:_.2f}".replace(".", ",").replace("_", ".")
print(f"Funcionários: {n}")
print(f"Média:   R$ {texto_media}")
print(f"Mediana: R$ {texto_med}")
print(f"Ganham menos que a média:   {sum(1 for s in salarios if s < media)} de {n}")
print(f"Ganham menos que a mediana: {sum(1 for s in salarios if s < mediana)} de {n}")
