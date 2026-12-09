# Capítulo 4 — Solução do exercício 4.1

# Exercício 4.1 — adivinhe o número
secreto = 37          # no cap. 11 vamos sortear ao acaso
tentativas = 5
acertou = False

while tentativas > 0 and not acertou:
    numero = int(input("Adivinhe o número (1 a 100): "))
    tentativas -= 1
    if numero == secreto:
        acertou = True
    elif numero < secreto:
        print(f"É maior. Restam {tentativas} tentativas.")
    else:
        print(f"É menor. Restam {tentativas} tentativas.")

if acertou:
    print(f"Acertou! Era {secreto}.")
else:
    print(f"Acabaram as tentativas. Era {secreto}.")
