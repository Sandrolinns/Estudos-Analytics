def media(*notas):
    """Média das notas recebidas; None se não houver nenhuma."""
    if len(notas) == 0:
        return None
    return sum(notas) / len(notas)


materias = {"História": (8, 6), "Matemática": (4, 7, 9), "Inglês": (10,), "Química": ()}

for materia, notas in materias.items():
    resultado = media(*notas)
    if resultado is None:
        print(f"{materia:<11} sem notas ainda")
    else:
        print(f"{materia:<11} {resultado:.2f}".replace(".", ","))

print("Todas juntas:", f"{media(8, 6, 4, 7, 9, 10):.2f}".replace(".", ","))
