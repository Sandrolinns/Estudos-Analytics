segundos = int(input("Duração da viagem em segundos: "))
km = int(input("Quilômetros do trajeto: "))

horas = segundos // 3600
minutos = (segundos % 3600) // 60
seg = segundos % 60
velocidade = km / (segundos / 3600)

print(f"Duração: {horas} h {minutos} min {seg} s")
print(f"Velocidade média: {velocidade:.1f} km/h".replace(".", ","))
