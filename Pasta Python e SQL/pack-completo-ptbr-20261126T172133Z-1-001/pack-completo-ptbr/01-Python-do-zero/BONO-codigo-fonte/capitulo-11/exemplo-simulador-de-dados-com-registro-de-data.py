# Capítulo 11 — Exemplo: Simulador de dados com registro de data e hora

import random
from datetime import datetime

QUANTIDADE = 2

jogada = [random.randint(1, 6) for _ in range(QUANTIDADE)]
soma = sum(jogada)
momento = datetime.now().strftime("%d/%m/%Y %H:%M")

print(f"Você tirou {jogada}: soma {soma}")
if jogada[0] == jogada[1]:
    print("Dupla! Jogue de novo.")

with open("jogadas.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write(f"{momento} - dados {jogada} - soma {soma}\n")
print("Registrado em jogadas.txt")
