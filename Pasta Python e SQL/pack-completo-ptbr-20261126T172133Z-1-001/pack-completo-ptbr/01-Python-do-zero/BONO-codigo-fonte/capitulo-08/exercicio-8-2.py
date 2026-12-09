# Capítulo 8 — Solução do exercício 8.2

def formatar_reais(valor):
    """Devolve o valor como texto: 'R$ 12.500,00'."""
    com_formato = f"{valor:,.2f}"                 # '12,500.00'
    com_formato = com_formato.replace(",", "X")   # '12X500.00'
    com_formato = com_formato.replace(".", ",")   # '12X500,00'
    com_formato = com_formato.replace("X", ".")   # '12.500,00'
    return "R$ " + com_formato


print(formatar_reais(12500))
print(formatar_reais(1234567.891))
print(formatar_reais(0.5))
