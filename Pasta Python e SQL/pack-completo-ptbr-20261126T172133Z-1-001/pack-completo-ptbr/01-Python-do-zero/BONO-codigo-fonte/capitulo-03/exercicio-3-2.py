# Capítulo 3 — Solução do exercício 3.2

# Exercício 3.2 — é bissexto?
ano = int(input("Ano: "))

if (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0:
    print(f"{ano} é bissexto: tem 366 dias")
else:
    print(f"{ano} não é bissexto: tem 365 dias")
