inscritos = {"26647378219": "Paula Guimarães", "88300596178": "Rodrigo Leal",
             "23306697044": "Cíntia Machado", "58715021130": "Eduardo Teixeira",
             "37285672211": "Nádia Ferraz", "37313391102": "Walter Bezerra"}
presencas = {
    "03/09": {"26647378219", "88300596178", "23306697044", "37285672211"},
    "10/09": {"26647378219", "23306697044", "58715021130", "37285672211"},
    "17/09": {"26647378219", "88300596178", "23306697044"},
}

todos = set(inscritos)                      # o conjunto das chaves (CPFs)
vieram_alguma = set()
vieram_todas = todos.copy()
for data, presentes in presencas.items():
    vieram_alguma |= presentes
    vieram_todas &= presentes
    faltaram = todos - presentes
    print(f"{data}: faltaram {', '.join(sorted(inscritos[c] for c in faltaram))}")

nunca = todos - vieram_alguma
print("Presença total:", sorted(inscritos[c] for c in vieram_todas))
print("Nunca vieram:", sorted(inscritos[c] for c in nunca))

# Certificado: no mínimo 2 de 3 aulas
aulas = len(presencas)
print("Com direito a certificado (2 de 3):")
for cpf, nome in sorted(inscritos.items(), key=lambda par: par[1]):
    vezes = sum(1 for presentes in presencas.values() if cpf in presentes)
    if vezes >= 2:
        cpf_texto = f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"
        print(f"  {nome} (CPF {cpf_texto}): {vezes}/{aulas}")
