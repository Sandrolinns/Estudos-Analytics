def para_numero(texto):
    """Converte 'R$ 12.500,50' em 12500.5. Lança ValueError se não der."""
    limpo = texto.replace("R$", "").replace(" ", "")
    limpo = limpo.replace(".", "").replace(",", ".")
    if limpo == "":
        raise ValueError("o valor está vazio")
    try:
        return float(limpo)
    except ValueError:
        raise ValueError(f"não entendi o valor {texto!r}")

testes = ["R$ 12.500,50", "12500", "1.250", "12,5", "doze mil", "   ", "R$ 3.000.000"]
for entrada in testes:
    try:
        print(f"{entrada!r:>16} -> {para_numero(entrada):>12.2f}")
    except ValueError as erro:
        print(f"{entrada!r:>16} -> ERRO: {erro}")
