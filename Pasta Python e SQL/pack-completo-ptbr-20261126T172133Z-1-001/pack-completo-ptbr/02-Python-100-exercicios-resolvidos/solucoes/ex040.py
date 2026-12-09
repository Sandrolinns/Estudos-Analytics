BR = str.maketrans(",.", ".,")
LARGURA = 32

nomes = ["Café torrado e moído 500 g", "Farinha de trigo 1 kg", "Biscoito recheado pacote família",
         "Leite integral longa vida 1 L"]
precos = [18.90, 5.49, 4.5, 5.29]
quantidades = [1, 3, 2, 6]

print("PADARIA PÃO QUENTE".center(LARGURA))
print("Av. Paulista 1234 - São Paulo".center(LARGURA))
print("=" * LARGURA)
total = 0
for i in range(len(nomes)):
    subtotal = precos[i] * quantidades[i]
    total = total + subtotal
    valor = f"{subtotal:,.2f}".translate(BR)
    nome = nomes[i][:LARGURA - len(valor) - 2]      # deixo 2 espaços de folga
    print(nome.ljust(LARGURA - len(valor)) + valor)
    if quantidades[i] > 1:
        unitario = f"{precos[i]:,.2f}".translate(BR)
        print(f"  {quantidades[i]} x {unitario}")
print("-" * LARGURA)
total_txt = f"R$ {total:,.2f}".translate(BR)
print("TOTAL".ljust(LARGURA - len(total_txt)) + total_txt)
print("=" * LARGURA)
print("Volte sempre!".center(LARGURA))
