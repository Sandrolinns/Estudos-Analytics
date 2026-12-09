def jogos_da_rodada(times):
    """Junta o primeiro com o último, o segundo com o penúltimo etc."""
    jogos = []
    for i in range(len(times) // 2):
        jogos.append((times[i], times[-1 - i]))
    return jogos


def girar(times):
    """Deixa o primeiro fixo e move o último para o segundo lugar."""
    return [times[0], times[-1]] + times[1:-1]


def tabela(times):
    """Lista de rodadas; cada rodada é uma lista de jogos (mandante, visitante)."""
    times = list(times)                 # cópia: não mexo na lista original
    if len(times) % 2 == 1:
        times.append("Folga")
    rodadas = []
    for _ in range(len(times) - 1):
        rodadas.append(jogos_da_rodada(times))
        times = girar(times)
    return rodadas

def mostrar(rodadas):
    for numero, jogos in enumerate(rodadas, start=1):
        print(f"Rodada {numero}:")
        for mandante, visitante in jogos:
            if visitante == "Folga":
                print(f"   {mandante} fica de folga")
            elif mandante == "Folga":
                print(f"   {visitante} fica de folga")
            else:
                print(f"   {mandante} vs {visitante}")


times = ["Os Moleques", "A Galera", "Bola Murcha", "Vila União", "Fortaleza"]
rodadas = tabela(times)
mostrar(rodadas)
print(f"{len(rodadas)} rodadas para {len(times)} times.")
