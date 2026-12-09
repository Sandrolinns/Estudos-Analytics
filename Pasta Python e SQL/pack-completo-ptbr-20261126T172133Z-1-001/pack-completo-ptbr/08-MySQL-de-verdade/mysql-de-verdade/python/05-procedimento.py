"""Capítulo 9 — Chamar o procedimento registrar_pedido do capítulo 4.

Assinatura: registrar_pedido(IN cliente, IN filial, IN produto, IN quantidade,
                             OUT pedido_id)
Tomás Ferreira (5) compra 3 pen drives (17) pelo site; quem despacha é a Paulista (1).
"""
from conexao import conectar

with conectar() as cnx, cnx.cursor() as cur:
    resultado = cur.callproc("registrar_pedido", (5, 1, 17, 3, 0))
    print("Argumentos de volta:", resultado)
    print("Pedido novo:", resultado[4])

    cur.execute("SELECT estoque FROM produtos WHERE id = %s", (17,))
    print("Estoque do pen drive:", cur.fetchone()[0])
