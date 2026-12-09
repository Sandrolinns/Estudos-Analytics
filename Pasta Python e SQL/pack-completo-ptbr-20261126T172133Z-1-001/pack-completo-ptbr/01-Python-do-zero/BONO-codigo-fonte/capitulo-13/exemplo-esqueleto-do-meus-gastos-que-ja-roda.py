# Capítulo 13 — Exemplo: Esqueleto do «Meus Gastos» que já roda

# app.py — esqueleto: o menu já roda, as opções não fazem nada
MENU = """
=== MEUS GASTOS ===
1) Registrar gasto
2) Listar gastos
3) Editar ou excluir
4) Resumo mensal
5) Exportar para CSV
6) Sair"""

def pendente(nome):
    print(f"[{nome}] ainda não foi programado")


def main():
    gastos = []
    while True:
        print(MENU)
        opcao = input("Opção: ").strip()
        if opcao == "6":
            print("Até a próxima!")
            break
        elif opcao in ("1", "2", "3", "4", "5"):
            pendente("opção " + opcao)
        else:
            print("Opção inválida, escolha de 1 a 6.")


if __name__ == "__main__":
    main()
