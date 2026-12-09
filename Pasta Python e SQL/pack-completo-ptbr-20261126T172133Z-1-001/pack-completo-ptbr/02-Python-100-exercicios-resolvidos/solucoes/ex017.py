dia = input("Dia: ").strip().lower()
hora = int(input("Hora (0-23): "))

semana = dia in ("segunda", "terça", "quarta", "quinta", "sexta")

if dia == "domingo":
    print("O consultório não atende aos domingos.")
elif semana and 8 <= hora < 20:
    print(f"Consulta confirmada: {dia} às {hora}:00.")
elif dia == "sábado" and 9 <= hora < 13:
    print(f"Consulta confirmada: {dia} às {hora}:00.")
elif semana:
    print("Fora do horário: de segunda a sexta atendemos das 8 às 20.")
elif dia == "sábado":
    print("Fora do horário: aos sábados atendemos das 9 às 13.")
else:
    print(f"Não entendi o dia '{dia}'.")
