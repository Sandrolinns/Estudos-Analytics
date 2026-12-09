# app.py — o menu: a única parte que conversa com o usuário
import dados
import logica


def main():
    itens = dados.carregar()
    while True:
        print("\n1) Adicionar  2) Remover  3) Mostrar  4) Sair")
        opcao = input("Opção: ").strip()
        if opcao == "1":
            logica.adicionar(itens, input("Produto: ").strip().lower())
            dados.salvar(itens)
        elif opcao == "2":
            if logica.remover(itens, input("Produto: ").strip().lower()):
                dados.salvar(itens)
            else:
                print("Não está na lista.")
        elif opcao == "3":
            for item in logica.ordenados(itens):
                print("-", item)
        elif opcao == "4":
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
