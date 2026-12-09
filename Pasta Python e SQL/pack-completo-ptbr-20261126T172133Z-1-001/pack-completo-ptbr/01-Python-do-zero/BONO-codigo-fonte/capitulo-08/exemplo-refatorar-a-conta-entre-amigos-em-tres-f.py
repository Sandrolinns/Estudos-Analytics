# Capítulo 8 — Exemplo: Refatorar a conta entre amigos em três funções

def calcular_total(total, gorjeta=10):
    """Devolve o total mais a gorjeta (percentual)."""
    return total + total * gorjeta / 100


def dividir_conta(total_com_gorjeta, pessoas):
    """Devolve quanto cada pessoa paga."""
    return total_com_gorjeta / pessoas


def mostrar_resumo(total_com_gorjeta, cada_um, pessoas):
    """Imprime o resumo na tela. Não devolve nada."""
    print(f"Total com gorjeta: R$ {total_com_gorjeta:.2f}")
    print(f"Cada uma das {pessoas} pessoas paga: R$ {cada_um:.2f}")


total = float(input("Total da conta: R$ "))
pessoas = int(input("Quantas pessoas? "))

total_com_gorjeta = calcular_total(total)
cada_um = dividir_conta(total_com_gorjeta, pessoas)
mostrar_resumo(total_com_gorjeta, cada_um, pessoas)
