precos = {"tomate": 7.20, "batata": 3.60, "cebola": 4.40, "cenoura": 5.20, "alface": 6.00}
pedido = [("batata", 3), ("pimentão", 1), ("tomate", 2), ("abóbora", 2), ("alface", 1)]

total = 0
for produto, quilos in pedido:
    preco = precos.get(produto)
    if preco is None:
        print(f"  {produto}: não temos hoje")
        continue
    subtotal = preco * quilos
    total += subtotal
    texto = f"{subtotal:_.2f}".replace(".", ",").replace("_", ".")
    print(f"  {produto} x {quilos} kg: R$ {texto}")

texto_total = f"{total:_.2f}".replace(".", ",").replace("_", ".")
print(f"Total: R$ {texto_total}")
print("Hoje temos:", ", ".join(sorted(precos)))
