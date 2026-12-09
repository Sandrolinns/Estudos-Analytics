import csv


def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


PRECO_KWH = 0.85
TAXA_FIXA = 10

with open("medidores.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["apto", "leitura_anterior", "leitura_atual"])
    escritor.writerows([["101", 45120, 45398], ["102", 30877, 31002], ["201", 51210, 51210],
                        ["202", 12005, 12640], ["T01", 9980, 10115]])

rateio = []
with open("medidores.csv", newline="", encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        consumo = int(linha["leitura_atual"]) - int(linha["leitura_anterior"])
        valor = round(TAXA_FIXA + consumo * PRECO_KWH, 2)
        rateio.append({"apto": linha["apto"], "kwh": consumo, "valor": valor})

with open("rateio.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.DictWriter(arquivo, fieldnames=["apto", "kwh", "valor"])
    escritor.writeheader()
    escritor.writerows(rateio)

total = 0
print(f"{'Apto':<6}{'kWh':>6}{'Valor':>15}")
for unidade in sorted(rateio, key=lambda u: u["valor"], reverse=True):
    total = total + unidade["valor"]
    print(f"{unidade['apto']:<6}{unidade['kwh']:>6}{reais(unidade['valor']):>15}")
print(f"Total a cobrar: {reais(total)}")
print("Gravado em rateio.csv:")
with open("rateio.csv", encoding="utf-8") as arquivo:
    print(arquivo.read().strip())
