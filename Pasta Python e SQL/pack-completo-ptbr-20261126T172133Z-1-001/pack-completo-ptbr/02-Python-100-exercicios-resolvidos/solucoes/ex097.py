from datetime import datetime, timedelta

with open("ponto.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("segunda 08:02 17:35\n")
    arquivo.write("terça 07:55 16:10\n")
    arquivo.write("quarta 08:30 19:02\n")
    arquivo.write("quinta 08:00 12:00\n")
    arquivo.write("sexta 07:58 17:58\n")

JORNADA = timedelta(hours=8)
total = timedelta()
extras = timedelta()

with open("ponto.txt", encoding="utf-8") as arquivo:
    for linha in arquivo:
        dia, entrada, saida = linha.split()
        trabalhado = datetime.strptime(saida, "%H:%M") - datetime.strptime(entrada, "%H:%M")
        total = total + trabalhado
        horas = trabalhado.seconds // 3600
        minutos = trabalhado.seconds % 3600 // 60
        detalhe = ""
        if trabalhado > JORNADA:
            extra = trabalhado - JORNADA
            extras = extras + extra
            detalhe = f"  (+{extra.seconds // 60} min extras)"
        print(f"{dia:<10} {entrada} às {saida}: {horas} h {minutos:02d} min{detalhe}")

print(f"Semana: {total.total_seconds() / 3600:.1f} h, extras: {extras.total_seconds() / 60:.0f} min".replace(".", ","))
