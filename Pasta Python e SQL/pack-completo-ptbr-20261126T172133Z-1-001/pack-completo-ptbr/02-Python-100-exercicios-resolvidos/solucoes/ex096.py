import json

estoque_inicial = [
    {"codigo": "CAF5", "nome": "Café 500 g", "quantidade": 24, "minimo": 10},
    {"codigo": "ACU1", "nome": "Açúcar 1 kg", "quantidade": 8, "minimo": 12},
    {"codigo": "OLE9", "nome": "Óleo 900 ml", "quantidade": 15, "minimo": 6},
    {"codigo": "MAC5", "nome": "Macarrão 500 g", "quantidade": 30, "minimo": 15},
]
with open("estoque.json", "w", encoding="utf-8") as arquivo:
    json.dump(estoque_inicial, arquivo, indent=2, ensure_ascii=False)

vendas_do_dia = [("CAF5", 6), ("OLE9", 4), ("MAC5", 12), ("CAF5", 9), ("PAO2", 1)]

with open("estoque.json", encoding="utf-8") as arquivo:
    estoque = json.load(arquivo)

por_codigo = {}
for produto in estoque:
    por_codigo[produto["codigo"]] = produto

for codigo, quantidade in vendas_do_dia:
    if codigo not in por_codigo:
        print(f"  Venda de {codigo} ignorada: não existe no estoque")
        continue
    por_codigo[codigo]["quantidade"] = por_codigo[codigo]["quantidade"] - quantidade

with open("estoque.json", "w", encoding="utf-8") as arquivo:
    json.dump(estoque, arquivo, indent=2, ensure_ascii=False)

print("Estoque no fechamento:")
for produto in estoque:
    aviso = ""
    if produto["quantidade"] < produto["minimo"]:
        aviso = f"  <- repor (mínimo {produto['minimo']})"
    print(f"  {produto['nome']:<14} {produto['quantidade']:>3}{aviso}")
