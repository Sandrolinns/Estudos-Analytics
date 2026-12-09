hortifrutis = ["Seu Zé", "Bom Preço", "Banca da Marta", "Japonês da Feira", "Sacolão Express"]
precos = [7.20, 6.60, 7.60, 6.20, 7.00]   # R$ por quilo de tomate

mais_barato = min(precos)
mais_caro = max(precos)
pos_barato = precos.index(mais_barato)
pos_caro = precos.index(mais_caro)
media = sum(precos) / len(precos)

texto_barato = f"{mais_barato:_.2f}".replace(".", ",").replace("_", ".")
texto_caro = f"{mais_caro:_.2f}".replace(".", ",").replace("_", ".")
texto_economia = f"{mais_caro - mais_barato:_.2f}".replace(".", ",").replace("_", ".")
texto_media = f"{media:_.2f}".replace(".", ",").replace("_", ".")

print(f"Mais barato: {hortifrutis[pos_barato]}, R$ {texto_barato} o quilo")
print(f"Mais caro: {hortifrutis[pos_caro]}, R$ {texto_caro} o quilo")
print(f"Economia por quilo se escolher bem: R$ {texto_economia}")
print(f"Média do bairro: R$ {texto_media}")
