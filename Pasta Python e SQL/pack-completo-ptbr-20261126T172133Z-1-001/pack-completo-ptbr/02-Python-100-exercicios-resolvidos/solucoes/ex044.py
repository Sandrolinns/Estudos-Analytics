inscritos = ["Marcos", "Tuca", "Fabinho", "Lucão", "Pedrão", "Serginho",
             "Ramon", "Naldo", "Gui", "Tomás", "Dani", "Kauã"]

time_a = inscritos[:5]
time_b = inscritos[5:10]
reservas = inscritos[10:]

print("Time A:", time_a)
print("Time B:", time_b)
print("Reservas:", reservas)
print("Primeiro a se inscrever:", inscritos[0])
print("Último a se inscrever:", inscritos[-1])
print("Os 3 últimos (se alguém faltar, eles entram):", inscritos[-3:])
print("Um sim, um não (vestem colete):", inscritos[::2])
