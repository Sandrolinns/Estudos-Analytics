"""Capítulo 9 — Conectar e conferir se funciona."""
from conexao import conectar

with conectar() as cnx:
    print("Conectado:", cnx.is_connected())
    print("Servidor:", cnx.server_info)
    with cnx.cursor() as cur:
        cur.execute("SELECT DATABASE(), COUNT(*) FROM clientes")
        print("Banco e clientes:", cur.fetchone())

print("Depois do with:", cnx.is_connected())
