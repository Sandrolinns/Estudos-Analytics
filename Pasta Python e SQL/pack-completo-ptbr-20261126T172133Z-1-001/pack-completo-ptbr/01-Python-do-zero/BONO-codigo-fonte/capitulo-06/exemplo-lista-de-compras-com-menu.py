# Capítulo 6 — Exemplo: Lista de compras com menu

# Lista de compras com menu
compras = []

while True:
    print("\n1) Adicionar  2) Remover  3) Ver lista  4) Sair")
    opcao = input("Opção: ")

    if opcao == "1":
        produto = input("Produto: ").strip().lower()
        if produto in compras:
            print("Já está na lista.")
        else:
            compras.append(produto)
            print(f"Adicionado: {produto}")
    elif opcao == "2":
        produto = input("Produto para remover: ").strip().lower()
        if produto in compras:
            compras.remove(produto)
            print(f"Removido: {produto}")
        else:
            print("Não está na lista.")

    elif opcao == "3":
        if len(compras) == 0:
            print("A lista está vazia.")
        else:
            compras.sort()
            for i, produto in enumerate(compras, start=1):
                print(f"{i}. {produto}")
    elif opcao == "4":
        print(f"Tchau. Faltam {len(compras)} produtos para comprar.")
        break
    else:
        print("Opção inválida.")
