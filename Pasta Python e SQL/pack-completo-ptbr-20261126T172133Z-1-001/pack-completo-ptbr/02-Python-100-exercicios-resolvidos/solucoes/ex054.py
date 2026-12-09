teatro = {"Ana", "Bruno", "Carla", "Diego", "Eva", "Fábio"}
violao = {"Carla", "Diego", "Gabi", "Hugo", "Ana"}

print("Fazem as duas oficinas:", sorted(teatro & violao))
print("Fazem alguma:", sorted(teatro | violao))
print("Só teatro:", sorted(teatro - violao))
print("Só violão:", sorted(violao - teatro))
print("Fazem uma só:", sorted(teatro ^ violao))
print(f"Sócios diferentes nas oficinas: {len(teatro | violao)}")
print("Todos os do violão fazem teatro?", violao <= teatro)
