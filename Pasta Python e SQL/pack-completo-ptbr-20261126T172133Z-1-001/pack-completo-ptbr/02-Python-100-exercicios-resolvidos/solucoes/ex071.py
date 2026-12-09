def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

while True:
    try:
        total = float(input("Total da conta: "))
        pessoas = int(input("Dividir entre quantas pessoas? "))
        por_pessoa = total / pessoas
    except ValueError:
        print("Digite números: o total com ponto decimal e as pessoas sem casas decimais.")
    except ZeroDivisionError:
        print("Não dá para dividir entre zero pessoas. Tente de novo.")
    else:
        break

print(f"Cada um paga {reais(por_pessoa)}")
