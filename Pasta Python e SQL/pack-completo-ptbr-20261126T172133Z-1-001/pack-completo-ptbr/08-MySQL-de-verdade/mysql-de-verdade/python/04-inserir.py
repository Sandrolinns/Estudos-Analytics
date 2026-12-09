"""Capítulo 9 — Inserir: o que acontece sem commit e com commit."""
from conexao import conectar

sql = """INSERT INTO clientes (nome, sobrenome, cpf, email, estado, data_cadastro)
         VALUES (%s, %s, %s, %s, %s, %s)"""
novo = ("Bruno", "Paz", "45777888100", "bpaz@gmail.com", "MT", "2025-12-20")


def contar(cpf):
    with conectar() as cnx, cnx.cursor() as cur:
        cur.execute("SELECT COUNT(*) FROM clientes WHERE cpf = %s", (cpf,))
        return cur.fetchone()[0]


with conectar() as cnx, cnx.cursor() as cur:   # 1) sem commit
    cur.execute(sql, novo)
    print("Inserido sem commit, id", cur.lastrowid)
print("Ficou gravado?", contar(novo[2]))

with conectar() as cnx, cnx.cursor() as cur:   # 2) com commit
    cur.execute(sql, novo)
    cnx.commit()
    print("Inserido com commit, id", cur.lastrowid)
print("Ficou gravado?", contar(novo[2]))
