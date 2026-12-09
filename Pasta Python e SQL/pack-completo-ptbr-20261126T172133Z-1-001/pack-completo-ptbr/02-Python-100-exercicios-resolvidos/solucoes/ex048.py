produtos = ["Pão francês (kg)", "Pão de queijo (kg)", "Sonho (dúzia)", "Pão de forma", "Bolo de fubá"]
balcao = [18, 40, 30, 12, 26]

atacado = balcao.copy()            # cópia independente, não um apelido
for i in range(len(atacado)):
    atacado[i] = round(atacado[i] * 0.85 / 0.5) * 0.5   # 15 % a menos, arredondado para R$ 0,50

print(f"{'Produto':<20}{'Balcão':>10}{'Atacado':>12}")
for produto, normal, com_desconto in zip(produtos, balcao, atacado):
    t1 = f"{normal:_.2f}".replace(".", ",").replace("_", ".")
    t2 = f"{com_desconto:_.2f}".replace(".", ",").replace("_", ".")
    print(f"{produto:<20}{'R$ ' + t1:>10}{'R$ ' + t2:>12}")

print("São a mesma lista?", atacado is balcao)
print("Balcão continua igual:", balcao)
