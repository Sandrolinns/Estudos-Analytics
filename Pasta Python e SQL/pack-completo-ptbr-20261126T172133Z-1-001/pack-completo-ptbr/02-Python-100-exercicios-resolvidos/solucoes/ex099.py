import csv
import json
from datetime import date, datetime, timedelta


def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


HOJE = date(2026, 10, 2)          # na vida real: date.today()

with open("boletos.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["fornecedor", "emissao", "valor", "prazo_dias"])
    escritor.writerows([["Moinho Paulista", "20/08/2026", "738.50", 30],
                        ["Laticínios Serra", "15/09/2026", "369.20", 30],
                        ["Embalagens Tietê", "28/09/2026", "167.20", 7],
                        ["Distribuidora Norte", "01/09/2026", "920", 60],
                        ["Gráfica do Bairro", "30/09/2026", "62.40", 0]])

boletos = []
with open("boletos.csv", newline="", encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        emissao = datetime.strptime(linha["emissao"], "%d/%m/%Y").date()
        vencimento = emissao + timedelta(days=int(linha["prazo_dias"]))
        dias = (vencimento - HOJE).days
        if dias < 0:
            situacao = f"vencido há {-dias} dias"
        elif dias <= 7:
            situacao = f"vence em {dias} dias"
        else:
            situacao = "em dia"
        boletos.append({"fornecedor": linha["fornecedor"], "vence": vencimento.isoformat(),
                        "valor": float(linha["valor"]), "situacao": situacao})

boletos.sort(key=lambda b: b["vence"])      # ISO (AAAA-MM-DD) se ordena bem como texto
vencidos = 0
total_vencido = 0
for b in boletos:
    vence = datetime.strptime(b["vence"], "%Y-%m-%d").strftime("%d/%m/%Y")
    print(f"{vence}  {b['fornecedor']:<22} {reais(b['valor']):>14}  {b['situacao']}")
    if b["situacao"].startswith("vencido"):
        vencidos = vencidos + 1
        total_vencido = total_vencido + b["valor"]

relatorio = {"data": HOJE.isoformat(), "vencidos": vencidos, "total_vencido": total_vencido,
             "boletos": boletos}
with open("relatorio_vencimentos.json", "w", encoding="utf-8") as arquivo:
    json.dump(relatorio, arquivo, indent=2, ensure_ascii=False)
print(f"Em {HOJE.strftime('%d/%m/%Y')}: {vencidos} boletos vencidos somando {reais(total_vencido)}.")
print("Relatório gravado em relatorio_vencimentos.json")
