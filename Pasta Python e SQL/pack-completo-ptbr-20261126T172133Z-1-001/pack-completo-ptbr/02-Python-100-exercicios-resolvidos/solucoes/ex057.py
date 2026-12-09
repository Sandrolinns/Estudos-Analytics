estoque = {
    "Furadeira de impacto 650 W": {"preco": 272, "estoque": 2, "minimo": 3},
    "Esmerilhadeira 115 mm":      {"preco": 208, "estoque": 5, "minimo": 2},
    "Caixa de parafusos 6 mm":    {"preco": 13, "estoque": 40, "minimo": 20},
    "Tinta acrílica 18 L":        {"preco": 164, "estoque": 1, "minimo": 4},
    "Trena 5 m":                  {"preco": 18, "estoque": 12, "minimo": 10},
}

valor_total = 0
print("Para repor:")
for nome, dados in estoque.items():
    valor_total += dados["preco"] * dados["estoque"]
    if dados["estoque"] < dados["minimo"]:
        faltam = dados["minimo"] - dados["estoque"]
        print(f"  {nome}: tem {dados['estoque']}, mínimo {dados['minimo']}, pedir {faltam}")

mais_valioso = max(estoque, key=lambda n: estoque[n]["preco"] * estoque[n]["estoque"])
estoque["Tinta acrílica 18 L"]["estoque"] += 6      # chegou o pedido

texto = f"{valor_total:_.2f}".replace(".", ",").replace("_", ".")
print(f"Valor do estoque: R$ {texto}")
print(f"Produto com mais dinheiro parado: {mais_valioso}")
print(f"Estoque de tinta depois do pedido: {estoque['Tinta acrílica 18 L']['estoque']}")
