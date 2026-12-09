def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def eh_bissexto(ano):
    """Bissexto se for múltiplo de 4, menos os de século que não forem múltiplos de 400."""
    return ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0)


def dias_do_mes(mes, ano):
    """Quantidade de dias do mês (1-12) naquele ano."""
    if mes == 2:
        if eh_bissexto(ano):
            return 29
        return 28
    if mes in (4, 6, 9, 11):
        return 30
    return 31


def aluguel_proporcional(aluguel, dia_entrada, mes, ano):
    """Parte do aluguel que corresponde do dia de entrada até o fim do mês."""
    dias = dias_do_mes(mes, ano)
    dias_ocupados = dias - dia_entrada + 1       # o dia da entrada conta
    return aluguel * dias_ocupados / dias

ALUGUEL = 2_400
for dia, mes, ano in [(10, 2, 2028), (10, 2, 2027), (20, 9, 2026), (1, 10, 2026)]:
    valor = aluguel_proporcional(ALUGUEL, dia, mes, ano)
    print(f"Entrada {dia:02d}/{mes:02d}/{ano} ({dias_do_mes(mes, ano)} dias): {reais(valor)}")
