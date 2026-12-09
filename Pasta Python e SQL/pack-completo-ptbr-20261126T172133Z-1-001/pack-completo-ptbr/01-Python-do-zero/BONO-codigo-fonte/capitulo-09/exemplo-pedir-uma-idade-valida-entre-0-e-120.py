# Capítulo 9 — Exemplo: Pedir uma idade válida entre 0 e 120

def pedir_idade():
    """Insiste até receber um inteiro entre 0 e 120 e o devolve."""
    while True:
        texto = input("Quantos anos você tem? ")
        try:
            idade = int(texto)
        except ValueError:
            print(f"«{texto}» não é um número inteiro. Tente de novo.")
            continue
        if 0 <= idade <= 120:
            return idade
        print("Uma idade precisa estar entre 0 e 120.")


idade = pedir_idade()
if idade >= 18:
    print(f"Você tem {idade}: pode tirar a carteira de motorista.")
else:
    print(f"Você tem {idade}: faltam {18 - idade} anos para a carteira.")
