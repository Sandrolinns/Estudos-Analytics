# (vendedor, mês, valor)
vendas = [
    ("Ana", "jul", 480), ("Beto", "jul", 380), ("Ana", "ago", 320),
    ("Carol", "jul", 600), ("Beto", "ago", 520), ("Ana", "jul", 240),
    ("Carol", "ago", 280), ("Beto", "set", 440), ("Ana", "set", 560),
]
meses = ["jul", "ago", "set"]

resumo = {}
for vendedor, mes, valor in vendas:
    if vendedor not in resumo:
        resumo[vendedor] = {}
    resumo[vendedor][mes] = resumo[vendedor].get(mes, 0) + valor

print(f"{'Vendedor':<9}" + "".join(f"{mes:>14}" for mes in meses + ["Total"]))
for vendedor in sorted(resumo):
    celulas = []
    for mes in meses:
        valor = resumo[vendedor].get(mes, 0)          # 0 se nesse mês não vendeu nada
        celulas.append("R$ " + f"{valor:_.2f}".replace(".", ",").replace("_", ".") if valor else "-")
    total = sum(resumo[vendedor].values())
    celulas.append("R$ " + f"{total:_.2f}".replace(".", ",").replace("_", "."))
    print(f"{vendedor:<9}" + "".join(f"{celula:>14}" for celula in celulas))

print("Melhor do mês:")
for mes in meses:
    melhor = max(resumo, key=lambda v: resumo[v].get(mes, 0))
    texto = f"{resumo[melhor][mes]:_.2f}".replace(".", ",").replace("_", ".")
    print(f"  {mes}: {melhor} com R$ {texto}")
