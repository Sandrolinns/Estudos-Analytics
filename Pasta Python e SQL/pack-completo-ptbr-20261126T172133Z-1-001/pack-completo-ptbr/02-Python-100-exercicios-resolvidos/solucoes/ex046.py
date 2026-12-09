# (time, pontos, gols pró, gols contra)
tabela = [
    ("Unidos da Vila Madalena", 14, 18, 9),
    ("Os Moleques do Brás", 17, 22, 10),
    ("Atlético Lapa", 14, 15, 15),
    ("Juventude Unida", 9, 11, 20),
    ("Esporte Clube Mooca", 17, 19, 8),
    ("Sportivo Pari", 14, 20, 11),
]

# Ordem: mais pontos primeiro; empate -> melhor saldo de gols; empate -> mais gols pró
classificacao = sorted(tabela, key=lambda t: (-t[1], -(t[2] - t[3]), -t[2]))

print(f"{'#':<3}{'Time':<26}{'Pts':>4}{'GP':>4}{'GC':>4}{'SG':>5}")
for posicao, (time, pts, gp, gc) in enumerate(classificacao, start=1):
    print(f"{posicao:<3}{time:<26}{pts:>4}{gp:>4}{gc:>4}{gp - gc:>+5}")

print("Classificados para o mata-mata:", [t[0] for t in classificacao[:2]])
print("Rebaixado:", classificacao[-1][0])
