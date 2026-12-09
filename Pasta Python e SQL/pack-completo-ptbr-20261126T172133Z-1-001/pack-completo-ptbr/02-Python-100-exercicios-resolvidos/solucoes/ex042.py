espera = ["Gomes", "Ribeiro", "Pereira"]
print("Sala de espera:", espera)

espera.append("Ferreira")
print("Chega Ferreira ->", espera)

espera.insert(0, "Dias (urgência)")
print("Urgência na frente ->", espera)

atendido = espera.pop(0)
print(f"Entra no consultório: {atendido}")
print("Continuam esperando:", espera)

print(f"Ribeiro está na posição {espera.index('Ribeiro') + 1} de {len(espera)}")
print("Pereira ainda está esperando?", "Pereira" in espera)
