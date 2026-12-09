amigos = ["Lúcia", "Marcos", "Sofia", "Nico"]
# (quem pagou, quanto, o quê)
gastos = [
    ("Lúcia", 128, "gasolina"),
    ("Marcos", 384, "apartamento 3 noites"),
    ("Sofia", 96, "supermercado"),
    ("Lúcia", 32, "pedágios"),
]

total = sum(valor for _, valor, _ in gastos)
por_pessoa = total / len(amigos)
saldos = []
for nome in amigos:
    pago = sum(valor for quem, valor, _ in gastos if quem == nome)
    saldos.append((nome, pago - por_pessoa))   # positivo = tem a receber, negativo = deve

texto_total = f"{total:_.2f}".replace(".", ",").replace("_", ".")
texto_pp = f"{por_pessoa:_.2f}".replace(".", ",").replace("_", ".")
print(f"Total da viagem: R$ {texto_total} -> R$ {texto_pp} para cada um")
for nome, saldo in saldos:
    texto = f"{abs(saldo):_.2f}".replace(".", ",").replace("_", ".")
    if saldo > 0:
        print(f"  {nome:<8}a receber R$ {texto:>10}")
    elif saldo < 0:
        print(f"  {nome:<8}deve      R$ {texto:>10}")
    else:
        print(f"  {nome:<8}está quite")

# Segunda parte: quem transfere para quem
devedores = sorted([(n, -s) for n, s in saldos if s < 0], key=lambda x: -x[1])
credores = sorted([(n, s) for n, s in saldos if s > 0], key=lambda x: -x[1])
print("Transferências (Pix):")
while devedores and credores:
    devedor, deve = devedores[0]
    credor, recebe = credores[0]
    valor = min(deve, recebe)
    texto = f"{valor:_.2f}".replace(".", ",").replace("_", ".")
    print(f"  {devedor} -> {credor}: R$ {texto}")
    devedores[0] = (devedor, deve - valor)
    credores[0] = (credor, recebe - valor)
    if devedores[0][1] == 0:
        devedores.pop(0)
    if credores[0][1] == 0:
        credores.pop(0)
