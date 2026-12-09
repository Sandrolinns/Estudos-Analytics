PRECO_ADULTO = 20
PRECO_SOCIO = 16
PRECO_CRIANCA = 12

ingressos = int(input("Ingressos vendidos: "))
arrecadado = int(input("Total arrecadado: "))

print(f"Combinações possíveis para R$ {arrecadado:,} com {ingressos} ingressos:".replace(",", "."))
solucoes = 0
for adultos in range(ingressos + 1):
    for socios in range(ingressos + 1 - adultos):
        criancas = ingressos - adultos - socios
        total = (adultos * PRECO_ADULTO + socios * PRECO_SOCIO
                 + criancas * PRECO_CRIANCA)
        if total == arrecadado:
            solucoes = solucoes + 1
            print(f"  {adultos} adultos, {socios} sócios, {criancas} crianças")

if solucoes == 0:
    print("  Nenhuma: confira o caixa, os números não fecham.")
else:
    print(f"{solucoes} combinações possíveis.")
