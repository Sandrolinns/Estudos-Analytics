def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def arredondar(valor, passo=0.5):
    """Arredonda para o múltiplo de `passo` mais próximo (para cima no empate)."""
    return int(valor / passo + 0.5) * passo


pesagens = [12.12, 12.25, 34.87, 9.90, 25.75]
for valor in pesagens:
    print(f"{reais(valor):>10} -> {reais(arredondar(valor))}")
print("Em múltiplos de R$ 1:", reais(arredondar(34.87, 1)))
