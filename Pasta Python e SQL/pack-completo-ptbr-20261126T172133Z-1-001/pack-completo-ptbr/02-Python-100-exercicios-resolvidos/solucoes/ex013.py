LIMITE = 110

velocidade = int(input("Velocidade medida (km/h): "))
excesso = velocidade - LIMITE
porcentagem = excesso / LIMITE * 100

if excesso <= 0:
    print("Sem infração. Boa viagem.")
elif porcentagem <= 20:
    print(f"Infração média: {excesso} km/h acima do limite.")
elif porcentagem <= 50:
    print(f"Infração grave: {excesso} km/h acima do limite.")
else:
    print(f"Infração gravíssima: {excesso} km/h acima do limite.")
    print("Suspensão do direito de dirigir.")
