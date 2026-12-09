inscritos = ["Lau.Pereira@gmail.com", "nico_s@hotmail.com", "lau.pereira@gmail.com ",
             "MARTA@yahoo.com.br", "nico_s@hotmail.com", "paulo.r@gmail.com",
             "marta@yahoo.com.br", "sofi@uol.com.br", "Paulo.R@gmail.com"]

vistos = set()
unicos = []
for email in inscritos:
    limpo = email.strip().lower()
    if limpo not in vistos:
        vistos.add(limpo)
        unicos.append(limpo)

por_dominio = {}
for email in unicos:
    dominio = email.split("@")[1]
    por_dominio[dominio] = por_dominio.get(dominio, 0) + 1

print(f"Inscrições recebidas: {len(inscritos)}")
print(f"Endereços únicos: {len(unicos)} ({len(inscritos) - len(unicos)} repetidos descartados)")
print("Lista limpa:", unicos)
print("Por domínio:")
for dominio, quantidade in sorted(por_dominio.items()):
    print(f"  {dominio}: {quantidade}")
