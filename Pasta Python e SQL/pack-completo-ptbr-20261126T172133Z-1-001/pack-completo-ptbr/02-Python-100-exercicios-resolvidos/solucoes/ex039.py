SEM_ACENTOS = str.maketrans("áàâãéêíóôõúüç", "aaaaeeiooouuc")

frases = [
    "Anotaram a data da maratona",
    "Socorram-me, subi no ônibus em Marrocos",
    "A base do teto desaba",
    "Roma me tem amor",
    "Roma me tem amado",
]

for frase in frases:
    limpa = ""
    for caractere in frase.lower().translate(SEM_ACENTOS):
        if caractere.isalnum():          # letras e números; espaços e sinais ficam de fora
            limpa = limpa + caractere

    esquerda = 0
    direita = len(limpa) - 1
    while esquerda < direita and limpa[esquerda] == limpa[direita]:
        esquerda = esquerda + 1
        direita = direita - 1

    print(f"{frase} -> {limpa}")
    if esquerda >= direita:
        print("   É palíndromo.")
    else:
        print(f"   Não é palíndromo: falha em '{limpa[esquerda]}' vs '{limpa[direita]}'"
              f" (posições {esquerda} e {direita}).")
