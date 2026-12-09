votos_a = 0
votos_b = 0
brancos = 0

while True:
    voto = input("Voto (A / B / branco / fim): ").strip().lower()
    if voto == "fim":
        break
    if voto == "a":
        votos_a = votos_a + 1
    elif voto == "b":
        votos_b = votos_b + 1
    elif voto == "branco":
        brancos = brancos + 1
    else:
        print("  Voto inválido, anulado.")

total = votos_a + votos_b + brancos
print(f"Chapa A: {votos_a} ({votos_a / total * 100:.1f} %)".replace(".", ","))
print(f"Chapa B: {votos_b} ({votos_b / total * 100:.1f} %)".replace(".", ","))
print(f"Em branco: {brancos}")
if votos_a > votos_b:
    print("A chapa A venceu.")
elif votos_b > votos_a:
    print("A chapa B venceu.")
else:
    print("Empate: vai haver segundo turno.")
