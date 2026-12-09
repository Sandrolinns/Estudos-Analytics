# desafio-08.py — na aba Vendedores do relatorio-vendas.xlsx pinta de verde o melhor mês de cada vendedor
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import PatternFill

BASE = Path(__file__).parent
ARQUIVO = BASE / "saidas" / "relatorio-vendas.xlsx"
VERDE = PatternFill("solid", fgColor="D4EDDA")

wb = load_workbook(ARQUIVO)
ws = wb["Vendedores"]
ultima_coluna = ws.max_column - 1           # a última é "Total": fica fora da comparação
for linha in ws.iter_rows(min_row=2, max_row=ws.max_row - 1):   # a última linha também é "Total"
    meses = linha[1:ultima_coluna]           # células da coluna B até o último mês
    melhor = max(meses, key=lambda celula: celula.value)
    melhor.fill = VERDE
    print(f"{linha[0].value}: melhor mês {ws.cell(row=1, column=melhor.column).value} "
          f"com R$ {melhor.value:,.0f}".replace(",", "."))

wb.save(ARQUIVO)
print("Pronto: aba Vendedores atualizada")
