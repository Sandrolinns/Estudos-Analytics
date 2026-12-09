import json

precos = {"café": 6, "pingado": 8, "pão de queijo": 5, "misto quente": 15}

with open("cafeteria.json", "w", encoding="utf-8") as arquivo:
    json.dump(precos, arquivo, indent=2, ensure_ascii=False)

with open("cafeteria.json", encoding="utf-8") as arquivo:
    print(arquivo.read())

with open("cafeteria.json", encoding="utf-8") as arquivo:
    carregados = json.load(arquivo)

carregados["café"] = 7
carregados["água"] = 4
with open("cafeteria.json", "w", encoding="utf-8") as arquivo:
    json.dump(carregados, arquivo, indent=2, ensure_ascii=False)

print(f"Produtos gravados: {len(carregados)}")
print(f"O café agora custa R$ {carregados['café']:,}".replace(",", "."))
