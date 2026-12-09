votos = ["Júlia", "Tomás", "Júlia", "Bia", "Tomás", "Júlia",
         "Bia", "Júlia", "Tomás", "Theo", "Júlia", "Tomás"]

contagem = {}
for voto in votos:
    contagem[voto] = contagem.get(voto, 0) + 1

print("Votos registrados:", len(votos))
for candidato, quantidade in sorted(contagem.items(), key=lambda par: -par[1]):
    porcentagem = quantidade / len(votos) * 100
    palavra = "voto" if quantidade == 1 else "votos"
    print(f"  {candidato:<9}{quantidade:>2} {palavra:<6}{porcentagem:5.1f} %")

vencedor = max(contagem, key=contagem.get)
print(f"Representante da turma: {vencedor}")
