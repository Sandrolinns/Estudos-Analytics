"""Capítulo 9 — Por que nunca montar o SQL com f-strings.

Exemplo inofensivo: só lê. O que o usuário "digitou" num buscador de
clientes por CPF não é um CPF, e sim um pedaço de SQL.
"""
from conexao import conectar

cpf = "x' OR '1'='1"

with conectar() as cnx, cnx.cursor() as cur:
    # ERRADO: o texto do usuário fica grudado dentro do SQL
    sql = f"SELECT sobrenome FROM clientes WHERE cpf = '{cpf}'"
    print(sql)
    cur.execute(sql)
    print("Com f-string:", len(cur.fetchall()), "clientes")

    # CERTO: o SQL vai com %s e o valor viaja à parte
    cur.execute("SELECT sobrenome FROM clientes WHERE cpf = %s", (cpf,))
    print("Com %s:", len(cur.fetchall()), "clientes")
