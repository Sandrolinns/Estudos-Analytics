# app.py — o menu: a única parte que conversa com o usuário
from datetime import date

import armazem
import relatorios
from modelos import CATEGORIAS, Gasto

MENU = """
=== MEUS GASTOS ===
1) Registrar gasto
2) Listar gastos
3) Editar ou excluir
4) Resumo mensal
5) Exportar para CSV
6) Sair"""


def pedir_data():
    hoje = date.today().isoformat()
    while True:
        texto = input(f"Data [Enter = {hoje}]: ").strip()
        if texto == "":
            return hoje
        try:
            return date.fromisoformat(texto).isoformat()
        except ValueError:
            print("Data inválida. Formato: 2026-09-26")


def pedir_categoria():
    print("Categorias:", ", ".join(CATEGORIAS))
    while True:
        categoria = input("Categoria: ").strip().lower()
        if categoria in CATEGORIAS:
            return categoria
        print("Escolha uma da lista.")


def pedir_valor():
    while True:
        try:
            valor = float(input("Valor: ").replace(",", "."))
        except ValueError:
            print("Digite um número, por exemplo 45,50")
            continue
        if valor > 0:
            return valor
        print("O valor tem que ser maior que zero.")


def mostrar(gastos):
    for numero, gasto in enumerate(gastos, start=1):
        print(f"{numero:>3}. {gasto}")


def registrar(gastos):
    gasto = Gasto(pedir_data(), pedir_categoria(), pedir_valor(),
                  input("Descrição: ").strip())
    gastos.append(gasto)
    armazem.salvar(gastos)
    print("Salvo:", gasto)


def listar(gastos):
    mes = input("Mês [AAAA-MM, Enter = todos]: ").strip()
    categoria = input("Categoria [Enter = todas]: ").strip().lower()
    filtrados = relatorios.filtrar(gastos, mes, categoria)
    if not filtrados:
        print("Nenhum gasto com esse filtro.")
        return
    mostrar(filtrados)
    print(f"Total: R$ {relatorios.total(filtrados):.2f}")


def editar_ou_excluir(gastos):
    if not gastos:
        print("Ainda não há gastos.")
        return
    mostrar(gastos)
    try:
        posicao = int(input("Número do gasto: ")) - 1
    except ValueError:
        print("Digite um número.")
        return
    if not 0 <= posicao < len(gastos):
        print("Esse número não existe.")
        return
    acao = input("[E]ditar valor e descrição / E[x]cluir: ").strip().lower()
    if acao == "x":
        gastos.pop(posicao)
        print("Excluído.")
    elif acao == "e":
        gastos[posicao].valor = pedir_valor()
        gastos[posicao].descricao = input("Descrição: ").strip()
        print("Atualizado:", gastos[posicao])
    else:
        print("Nada foi alterado.")
        return
    armazem.salvar(gastos)


def resumo(gastos):
    mes = input("Mês [AAAA-MM, Enter = atual]: ").strip()
    if mes == "":
        mes = date.today().isoformat()[:7]
    print(relatorios.resumo_mensal(gastos, mes))


def exportar(gastos):
    armazem.exportar_csv(gastos)
    print(f"Exportados {len(gastos)} gastos para gastos.csv")


def main():
    gastos = armazem.carregar()
    opcoes = {"1": registrar, "2": listar, "3": editar_ou_excluir,
              "4": resumo, "5": exportar}
    while True:
        print(MENU)
        opcao = input("Opção: ").strip()
        if opcao == "6":
            print("Até a próxima!")
            break
        if opcao in opcoes:
            opcoes[opcao](gastos)
        else:
            print("Opção inválida, escolha de 1 a 6.")


if __name__ == "__main__":
    main()
