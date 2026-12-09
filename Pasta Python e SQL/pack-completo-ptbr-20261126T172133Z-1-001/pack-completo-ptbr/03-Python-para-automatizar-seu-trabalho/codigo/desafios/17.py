# desafio-17.py — diferença entre o dólar turismo e o comercial, uma única linha por dia
from pathlib import Path
from datetime import datetime
import requests
from openpyxl import Workbook, load_workbook

BASE = Path(__file__).parent
PLANILHA = BASE / "saidas" / "dolar-turismo.xlsx"
URL = "https://economia.awesomeapi.com.br/json/last/USD-BRL,USD-BRLT"   # comercial e turismo numa consulta só
COLUNAS = ["Data", "Comercial venda", "Turismo venda", "Diferença %"]


def ja_rodou_hoje(aba, hoje):
    datas = [linha[0] for linha in aba.iter_rows(min_row=2, values_only=True)]
    return any(d == hoje or (hasattr(d, "date") and d.date() == hoje) for d in datas)


def main():
    hoje = datetime.now().date()
    if PLANILHA.exists():
        livro = load_workbook(PLANILHA)
        aba = livro.active
    else:
        livro = Workbook()
        aba = livro.active
        aba.append(COLUNAS)
    if ja_rodou_hoje(aba, hoje):
        print(f"Já existe uma linha de {hoje:%d/%m/%Y}; não acrescento nada.")
        return
    dados = requests.get(URL, timeout=20).json()
    comercial = float(dados["USDBRL"]["ask"])
    turismo = float(dados["USDBRLT"]["ask"])
    diferenca = round((turismo / comercial - 1) * 100, 1)
    aba.append([hoje, comercial, turismo, diferenca])
    livro.save(PLANILHA)
    print(f"Comercial R$ {comercial:.4f} · Turismo R$ {turismo:.4f} · Diferença {diferenca} %".replace(".", ","))


if __name__ == "__main__":
    main()
