def duracao(minutos):
    """Converte minutos num texto do tipo '2 h 35 min'."""
    horas = minutos // 60
    resto = minutos % 60
    if horas == 0:
        return f"{resto} min"
    if resto == 0:
        return f"{horas} h"
    return f"{horas} h {resto} min"


corridas = [("Guarulhos", 95), ("Centro", 40), ("Santos", 120), ("Osasco", 65)]

total = 0
for destino, minutos in corridas:
    total = total + minutos
    print(f"{destino:<10} {duracao(minutos)}")
print(f"Total dirigido: {duracao(total)}")
