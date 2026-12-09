# Capítulo 11 — Solução do exercício 11.1

from datetime import date


def ler_data(texto):
    """Converte "DD/MM/AAAA" em date. Devolve None se não for válida."""
    try:
        dia, mes, ano = texto.split("/")
        return date(int(ano), int(mes), int(dia))
    except ValueError:            # falta uma barra, não é número ou 31/02
        return None


alvo = ler_data(input("Data (DD/MM/AAAA): "))
if alvo is None:
    print("Data inválida. Use o formato DD/MM/AAAA.")
else:
    faltam = (alvo - date.today()).days
    if faltam > 0:
        print(f"Faltam {faltam} dias para {alvo.strftime('%d/%m/%Y')}.")
    elif faltam == 0:
        print("É hoje!")
    else:
        print(f"Essa data passou há {-faltam} dias.")
