# migrar.py — passa os gastos de gastos.json para gastos.db (uma única vez)
import json
import sqlite3

import armazem
from modelos import de_dict

ARQUIVO_JSON = "gastos.json"


def main():
    armazem.criar_tabela()
    ja_tem = armazem.contar()
    if ja_tem > 0:
        print(f"gastos.db já tem {ja_tem} gastos; não migro para não duplicar.")
        return
    try:
        with open(ARQUIVO_JSON, encoding="utf-8") as arquivo:
            gastos = [de_dict(d) for d in json.load(arquivo)]
    except FileNotFoundError:
        print(f"Não encontrei {ARQUIVO_JSON}: copie-o para esta pasta.")
        return
    try:
        armazem.adicionar_varios(gastos)
    except sqlite3.IntegrityError as erro:
        print("Um gasto não cumpre as regras da tabela:", erro)
        print("Nenhum foi migrado. Corrija o JSON e tente de novo.")
        return
    print(f"Migrados {len(gastos)} gastos de {ARQUIVO_JSON} para {armazem.BASE}.")


if __name__ == "__main__":
    main()
