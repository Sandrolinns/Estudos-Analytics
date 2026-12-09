"""Capítulo 9 — Exercício 22: um pedido que o procedimento recusa."""
import mysql.connector
from conexao import conectar


def contar_pedidos(cur):
    cur.execute("SELECT COUNT(*) FROM pedidos")
    return cur.fetchone()[0]


with conectar() as cnx, cnx.cursor() as cur:
    antes = contar_pedidos(cur)
    try:
        cur.callproc("registrar_pedido", (1, 1, 4, 10, 0))
        print("Pedido registrado")
    except mysql.connector.Error as e:
        print("Não foi possível registrar:", e.errno, e.msg)
    print("Pedidos antes:", antes, "| depois:", contar_pedidos(cur))
