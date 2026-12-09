# Capítulo 6 — Solução do exercício 6.2

temperaturas = [24.5, 27.0, 31.2, 29.8, 22.1, 25.6, 30.4]
media = sum(temperaturas) / len(temperaturas)
quentes = [t for t in temperaturas if t > media]   # filtra numa linha
print(quentes)
print(len(quentes))
