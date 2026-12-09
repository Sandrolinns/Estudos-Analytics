def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

socios = {}

def registrar():
    nome = input("Nome do sócio: ").strip().title()
    if not nome:
        raise ValueError("o nome não pode ficar vazio")
    valor = float(input("Mensalidade paga: "))
    if valor <= 0:
        raise ValueError("a mensalidade precisa ser maior que zero")
    socios[nome] = socios.get(nome, 0) + valor
    print(f"Anotado: {nome} pagou {reais(valor)}")

def listar():
    if not socios:
        print("Ainda não há pagamentos lançados.")
    for nome, total in sorted(socios.items()):
        print(f"  {nome:<16}{reais(total):>14}")

acoes = {"1": registrar, "2": listar}
while True:
    try:
        opcao = input("[1] Registrar pagamento  [2] Listar  [3] Sair > ").strip()
        if opcao == "3":
            break
        acao = acoes[opcao]
    except KeyError:
        print(f"A opção {opcao!r} não existe.")
        continue
    except EOFError:
        print("\nA entrada foi interrompida, encerrando mesmo assim.")
        break
    try:
        acao()
    except ValueError as erro:
        print(f"Dado inválido: {erro}")
print("Até logo.")
