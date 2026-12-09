BR = str.maketrans(",.", ".,")

linhas = [
    "03/09 ASSAI ATACADISTA         1.245,30",
    "05/09 DROGASIL LJ 0412            89,90",
    "09/09 POSTO SHELL MARGINAL       250,00",
    "15/09 NETFLIX.COM                 44,90",
]

total = 0
for linha in linhas:
    data = linha[0:5]
    estabelecimento = linha[6:30].strip()
    valor_txt = linha[30:].strip()                          # "1.245,30"
    valor = float(valor_txt.replace(".", "").replace(",", "."))
    total = total + valor
    valor_fmt = f"{valor:>10,.2f}".translate(BR)
    print(f"{data} | {estabelecimento:<22} | R$ {valor_fmt}")

print(f"Total da fatura: R$ {total:,.2f}".translate(BR))
