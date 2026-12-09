# Capítulo 2 — Solução do exercício 2.1

# Exercício 2.1 — conversor reais → dólares
cotacao = float(input("Cotação do dólar: R$ "))
reais = float(input("Reais para converter: R$ "))

dolares = reais / cotacao

print(f"R$ {reais:.2f} equivalem a USD {dolares:.2f}")
