def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def resumo(*precos):
    """Devolve (mínimo, máximo, média) dos preços recebidos."""
    minimo = min(precos)
    maximo = max(precos)
    media = sum(precos) / len(precos)
    return minimo, maximo, media


pesquisa = {
    "Pão francês (kg)": (16.90, 19.50, 18.40, 21.90, 17.30),
    "Pão de queijo (kg)": (59.90, 72.00, 64.50),
    "Pão de forma": (8.90, 9.70, 8.79, 10.50),
}

for produto, precos in pesquisa.items():
    barato, caro, medio = resumo(*precos)
    diferenca = (caro - barato) / barato * 100
    print(f"{produto:<18} mín {reais(barato):>11}  máx {reais(caro):>11}  "
          f"média {reais(medio):>11}  diferença {diferenca:.0f} %")
