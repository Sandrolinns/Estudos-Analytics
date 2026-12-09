# Capítulo 2 — Exemplo: Dividir a conta do bar com gorjeta

# conta.py — dividir a conta do bar com gorjeta
total = float(input("Total da conta: R$ "))
pessoas = int(input("Quantas pessoas? "))

gorjeta = total * 0.10
total_com_gorjeta = total + gorjeta
cada_um = total_com_gorjeta / pessoas

print(f"Gorjeta (10 %): R$ {gorjeta:.2f}")
print(f"Total com gorjeta: R$ {total_com_gorjeta:.2f}")
print(f"Cada um paga: R$ {cada_um:.2f}")
