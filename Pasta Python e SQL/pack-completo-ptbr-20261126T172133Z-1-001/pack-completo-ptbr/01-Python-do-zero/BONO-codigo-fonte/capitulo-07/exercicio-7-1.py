# Capítulo 7 — Solução do exercício 7.1

estoque = {"coxinha": 12, "chiclete": 30, "água": 6, "biscoito": 4}
vendas = ["coxinha", "água", "chiclete", "coxinha", "água", "biscoito",
          "água", "água", "biscoito", "água", "biscoito", "água", "biscoito"]

vendidos = {}
for produto in vendas:
    estoque[produto] -= 1                               # desconta uma unidade
    vendidos[produto] = vendidos.get(produto, 0) + 1    # padrão de contar

print("Vendas do dia:")
for produto, quantidade in vendidos.items():
    print(f"  {produto:<12} {quantidade}")

# compreensão sobre items(): filtra as chaves cujo valor é 0
zerados = [produto for produto, quantidade in estoque.items() if quantidade == 0]
print(f"Zerados: {zerados}")
