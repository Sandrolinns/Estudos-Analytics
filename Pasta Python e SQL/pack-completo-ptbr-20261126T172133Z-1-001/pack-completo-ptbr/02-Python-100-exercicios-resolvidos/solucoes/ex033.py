MAXIMO = 60

titulo = input("Título: ")
limpo = " ".join(titulo.split())            # tira os espaços sobrando
limpo = limpo[0].upper() + limpo[1:]        # primeira letra maiúscula

print(f"Limpo: {limpo}")
print(f"Tamanho: {len(limpo)} caracteres")
if len(limpo) > MAXIMO:
    cortado = limpo[:MAXIMO - 1].rstrip() + "…"
    print(f"Passa do máximo de {MAXIMO}: {cortado}")
else:
    print(f"Cabe no máximo de {MAXIMO}, sobram {MAXIMO - len(limpo)}.")
