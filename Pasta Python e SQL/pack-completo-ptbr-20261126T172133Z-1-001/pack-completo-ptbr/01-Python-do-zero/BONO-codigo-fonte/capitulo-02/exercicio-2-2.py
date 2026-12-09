# Capítulo 2 — Solução do exercício 2.2

# Exercício 2.2 — minutos em horas e minutos
minutos = int(input("Total de minutos: "))

horas = minutos // 60      # divisão inteira: horas completas
resto = minutos % 60       # o que sobra: minutos avulsos

print(f"{minutos} minutos são {horas} h {resto} min")
