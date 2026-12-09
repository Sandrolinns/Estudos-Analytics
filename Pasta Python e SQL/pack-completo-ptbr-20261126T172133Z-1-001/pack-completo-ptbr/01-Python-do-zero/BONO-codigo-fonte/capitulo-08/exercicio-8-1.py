# Capítulo 8 — Solução do exercício 8.1

def e_primo(n):
    """Devolve True se n for primo."""
    if n < 2:
        return False
    for divisor in range(2, n):
        if n % divisor == 0:
            return False          # achou um divisor: encerra aqui
    return True                   # nenhum divisor: é primo


def primos_ate(limite):
    """Devolve a lista de primos entre 2 e limite."""
    primos = []
    for numero in range(2, limite + 1):
        if e_primo(numero):
            primos.append(numero)
    return primos


print(e_primo(7), e_primo(10), e_primo(1))
print(primos_ate(30))
