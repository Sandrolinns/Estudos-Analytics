"""Capítulo 9 — Exercício 21: faturamento de um mês por filial."""
from datetime import date
from conexao import conectar

mes = input("Mês (AAAA-MM): ").strip()
ano, m = map(int, mes.split("-"))
desde = date(ano, m, 1)
ate = date(ano + m // 12, m % 12 + 1, 1)

sql = """SELECT f.nome AS filial, COUNT(DISTINCT p.id) AS pedidos,
                SUM(pi.quantidade * pi.preco_unitario) AS total
         FROM pedidos p
         JOIN filiais f       ON f.id = p.filial_id
         JOIN pedido_itens pi ON pi.pedido_id = p.id
         WHERE p.status <> 'cancelado' AND p.data >= %s AND p.data < %s
         GROUP BY f.nome
         ORDER BY total DESC"""

with conectar() as cnx, cnx.cursor(dictionary=True) as cur:
    cur.execute(sql, (desde, ate))
    linhas = cur.fetchall()

if not linhas:
    print("Sem vendas em", mes)
for f in linhas:
    reais = f"{f['total']:,.0f}".replace(",", ".")
    print(f"{f['filial']:<24} {f['pedidos']:>2} pedidos  R$ {reais:>7}")
