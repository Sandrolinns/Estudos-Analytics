veiculos = {"FBX3C21": "Marcela Rocha", "GHT5A08": "Jorge Paz", "QWE7B44": "Marcela Rocha",
            "RTY2D90": "Lucas Vieira", "KLM6E13": "Jorge Paz", "PQS8F67": "Marcela Rocha"}

por_dono = {}
for placa, dono in veiculos.items():
    por_dono.setdefault(dono, []).append(placa)

for dono in sorted(por_dono):
    placas = por_dono[dono]
    print(f"{dono}: {len(placas)} veículo(s) -> {', '.join(placas)}")

frota = [d for d, p in por_dono.items() if len(p) >= 3]
print("Tarifa frota (3 ou mais):", frota)

placa = "RTY2D90"
print(f"De quem é {placa}? {veiculos.get(placa, 'placa não cadastrada')}")
placa = "AAA0A00"
print(f"De quem é {placa}? {veiculos.get(placa, 'placa não cadastrada')}")
