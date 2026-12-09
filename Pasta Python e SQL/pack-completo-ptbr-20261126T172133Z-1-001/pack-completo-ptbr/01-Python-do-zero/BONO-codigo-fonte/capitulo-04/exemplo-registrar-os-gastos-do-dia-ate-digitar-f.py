# Capítulo 4 — Exemplo: Registrar os gastos do dia até digitar «fim»

# gastos_dia.py — registrar gastos até digitar "fim"
total = 0
quantidade = 0

while True:
    dado = input("Gasto (ou 'fim' para terminar): R$ ")
    if dado == "fim":
        break
    gasto = float(dado)
    total += gasto
    quantidade += 1
    print(f"  Você já tem {quantidade} gastos, total R$ {total:.2f}")

print(f"Você registrou {quantidade} gastos. Total do dia: R$ {total:.2f}")
if quantidade > 0:
    print(f"Média por gasto: R$ {total / quantidade:.2f}")
