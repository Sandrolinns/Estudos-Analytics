def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def taxa_mensal(taxa_anual):
    """Converte uma taxa nominal anual em % numa taxa mensal decimal."""
    return taxa_anual / 100 / 12


def parcela_price(capital, taxa, parcelas):
    """Parcela fixa da Tabela Price para `capital` a `taxa` mensal em `parcelas` meses."""
    return capital * taxa / (1 - (1 + taxa) ** -parcelas)

def tabela_amortizacao(capital, taxa_anual, parcelas):
    """Imprime a tabela mês a mês e devolve (total pago, total de juros)."""
    taxa = taxa_mensal(taxa_anual)
    parcela = parcela_price(capital, taxa, parcelas)
    saldo = capital
    juros_total = 0
    print(f"{'Mês':>3} {'Parcela':>14} {'Juros':>14} {'Capital':>14} {'Saldo':>14}")
    for mes in range(1, parcelas + 1):
        juros = saldo * taxa
        amortiza = parcela - juros
        saldo = saldo - amortiza
        juros_total = juros_total + juros
        print(f"{mes:>3} {reais(parcela):>14} {reais(juros):>14} {reais(amortiza):>14} {reais(abs(saldo)):>14}")
    return parcela * parcelas, juros_total


CAPITAL = 5_000
print(f"Empréstimo de {reais(CAPITAL)} em 6 parcelas, taxa nominal de 36 % ao ano")
pago, juros = tabela_amortizacao(CAPITAL, 36, 6)
print(f"Total pago: {reais(pago)} (juros: {reais(juros)})")
