def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def preco_com_desconto(preco, porcentagem=10):
    """Devolve o preço com o desconto aplicado (10 % se não for indicado outro)."""
    return preco * (1 - porcentagem / 100)


tenis = preco_com_desconto(359.90)                       # usa os 10 % padrão
bota = preco_com_desconto(579.90, 25)                    # posicional
chinelo = preco_com_desconto(49.90, porcentagem=0)       # com nome
mocassim = preco_com_desconto(porcentagem=15, preco=319.90)

print("Tênis casual:  ", reais(359.90), "->", reais(tenis))
print("Bota de couro: ", reais(579.90), "->", reais(bota))
print("Chinelo:       ", reais(49.90), "->", reais(chinelo))
print("Mocassim:      ", reais(319.90), "->", reais(mocassim))
print("Os quatro, na promoção:", reais(tenis + bota + chinelo + mocassim))
