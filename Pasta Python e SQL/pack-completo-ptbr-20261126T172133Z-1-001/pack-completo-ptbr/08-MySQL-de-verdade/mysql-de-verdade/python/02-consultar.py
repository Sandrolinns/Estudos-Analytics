"""Capítulo 9 — Consultar com parâmetros: tuplas e dicionários."""
from conexao import conectar

sql = """SELECT id, nome, preco, estoque
         FROM produtos
         WHERE categoria_id = %s AND preco >= %s
         ORDER BY preco DESC"""

with conectar() as cnx:
    with cnx.cursor() as cur:
        cur.execute(sql, (1, 4000))
        linhas = cur.fetchall()
        print(len(linhas), "notebooks de R$ 4.000 ou mais")
        print(linhas[0])

    with cnx.cursor(dictionary=True) as cur:
        cur.execute(sql, (3, 200))
        for p in cur.fetchall():
            print(p['id'], p['nome'], p['preco'])
