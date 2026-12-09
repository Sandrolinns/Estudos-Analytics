# Capítulo 3 — Solução do exercício 3.1

# Exercício 3.1 — preço do ingresso do cinema
idade = int(input("Idade: "))
dia = input("Dia da semana: ")

preco = 30

if dia == "quarta" or idade < 12 or idade >= 60:
    preco = preco / 2   # meia-entrada, não acumulável

print(f"Você paga R$ {preco:.0f}")
