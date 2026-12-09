import csv


def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


socios = [("Alves, Marta", 3, 3), ("Barbosa, Raul", 3, 1), ("Cardoso, Inês", 3, 3),
          ("Duarte, Léo", 3, 0), ("Esteves, Ana", 2, 1)]
MENSALIDADE = 80

with open("socios.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["socio", "mensalidades_vencidas", "mensalidades_pagas"])
    for nome, vencidas, pagas in socios:
        escritor.writerow([nome, vencidas, pagas])

divida_total = 0
inadimplentes = 0
with open("socios.csv", newline="", encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        devem = int(linha["mensalidades_vencidas"]) - int(linha["mensalidades_pagas"])
        if devem > 0:
            inadimplentes = inadimplentes + 1
            divida = devem * MENSALIDADE
            divida_total = divida_total + divida
            print(f"{linha['socio']:<16} deve {devem} mensalidade(s): {reais(divida)}")

print(f"Inadimplentes: {inadimplentes} de {len(socios)}")
print(f"Dívida total: {reais(divida_total)}")
