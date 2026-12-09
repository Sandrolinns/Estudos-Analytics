agenda = {"09:00": "Barbosa", "09:30": "Almeida", "10:30": "Leite", "11:00": "Souza"}
pedidos = [("10:00", "Rocha"), ("09:30", "Vieira"), ("11:30", "Oliveira")]

for hora, paciente in pedidos:
    if hora in agenda:
        print(f"{hora} ocupado por {agenda[hora]}: {paciente} vai para a lista de espera")
    else:
        agenda[hora] = paciente
        print(f"{hora} marcado para {paciente}")

cancelado = agenda.pop("10:30")
print(f"{cancelado} cancelou, 10:30 liberado")

print("Agenda do dia:")
for hora in sorted(agenda):
    print(f"  {hora}  {agenda[hora]}")
print(f"Horários ocupados: {len(agenda)}")
