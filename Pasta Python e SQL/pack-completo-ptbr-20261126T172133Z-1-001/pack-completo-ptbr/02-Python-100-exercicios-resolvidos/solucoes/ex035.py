mensagem = input("Mensagem: ")
deslocamento = int(input("Deslocamento: "))

cifrada = ""
for letra in mensagem:
    if "a" <= letra <= "z":
        base = ord("a")
    elif "A" <= letra <= "Z":
        base = ord("A")
    else:
        cifrada = cifrada + letra      # espaços, números, ç, acentos: ficam iguais
        continue
    posicao = ord(letra) - base               # 0 a 25
    nova = (posicao + deslocamento) % 26      # dá a volta depois do z
    cifrada = cifrada + chr(base + nova)

print(f"Cifrada: {cifrada}")
