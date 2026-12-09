# relatorio.py — dá formato de relatório ao resumo-vendas.xlsx e salva como relatorio-vendas.xlsx
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

BASE = Path(__file__).parent
ENTRADA = BASE / "saidas" / "resumo-vendas.xlsx"
SAIDA = BASE / "saidas" / "relatorio-vendas.xlsx"

AZUL = PatternFill("solid", fgColor="0B1F3A")
VERDE = PatternFill("solid", fgColor="D4EDDA")
VERMELHO = PatternFill("solid", fgColor="F8D7DA")
MOEDA = '"R$" #,##0'


def formatar_aba(ws):
    """Cabeçalho azul, formato por tipo de coluna, larguras automáticas e primeira linha congelada."""
    for celula in ws[1]:
        celula.font = Font(bold=True, color="FFFFFF")
        celula.fill = AZUL
        celula.alignment = Alignment(horizontal="center")
    for coluna in ws.iter_cols(min_row=2):
        titulo = str(ws.cell(row=1, column=coluna[0].column).value)
        for celula in coluna:
            if titulo.startswith(("Total", "Ticket", "Preço", "2026-")):
                celula.number_format = MOEDA
            elif titulo.startswith("%"):
                celula.number_format = '0.0" %"'
            elif titulo == "Data":
                celula.number_format = "DD/MM/YYYY"
    for coluna in ws.columns:
        tamanho = max((len(str(c.value)) for c in coluna if c.value is not None), default=0)
        ws.column_dimensions[get_column_letter(coluna[0].column)].width = min(tamanho + 4, 40)
    ws.freeze_panes = "A2"


def coluna_chamada(ws, titulo):
    """Número da coluna cujo cabeçalho é `titulo`."""
    for celula in ws[1]:
        if celula.value == titulo:
            return celula.column
    raise KeyError(f"Não existe uma coluna '{titulo}' na aba {ws.title}")


wb = load_workbook(ENTRADA)
for ws in wb.worksheets:
    formatar_aba(ws)
    print(f"Aba {ws.title}: {ws.max_row - 1} linhas com formato")

# no Resumo: verde os meses acima da média, vermelho os abaixo
ws = wb["Resumo"]
col = coluna_chamada(ws, "Total")
totais = [ws.cell(row=f, column=col).value for f in range(2, ws.max_row + 1)]
media = sum(totais) / len(totais)
for f in range(2, ws.max_row + 1):
    celula = ws.cell(row=f, column=col)
    celula.fill = VERDE if celula.value >= media else VERMELHO
print(f"Média mensal: R$ {media:,.0f}".replace(",", "."))

# e um gráfico de barras com o total por mês
grafico = BarChart()
grafico.title = "Vendas por mês"
grafico.add_data(Reference(ws, min_col=col, min_row=1, max_row=ws.max_row), titles_from_data=True)
grafico.set_categories(Reference(ws, min_col=1, min_row=2, max_row=ws.max_row))
grafico.width, grafico.height = 24, 11
grafico.legend = None
ws.add_chart(grafico, "G2")

# em Vendedores: a linha de totais em negrito
ws = wb["Vendedores"]
for celula in ws[ws.max_row]:
    celula.font = Font(bold=True)

wb.save(SAIDA)
print(f"Pronto: {SAIDA.name}")
