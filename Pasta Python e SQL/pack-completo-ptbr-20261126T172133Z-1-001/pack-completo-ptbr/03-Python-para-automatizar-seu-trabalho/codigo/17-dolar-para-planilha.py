# dolar.py — consulta a cotação do dólar comercial e acrescenta a um histórico no Excel
from pathlib import Path
from datetime import datetime
import requests
from openpyxl import Workbook, load_workbook

BASE = Path(__file__).parent
PLANILHA = BASE / "saidas" / "dolar.xlsx"
MOEDAS = ["USD-BRL"]                            # outras: "EUR-BRL", "GBP-BRL", "ARS-BRL"...
URL = "https://economia.awesomeapi.com.br/json/last/" + ",".join(MOEDAS)   # AwesomeAPI, grátis e sem cadastro
COLUNAS = ["Data", "Hora", "Moeda", "Compra", "Venda", "Variação %", "Atualizado"]


def consultar(url):
    """Pede as cotações à API e devolve o dicionário com uma entrada por moeda."""
    resposta = requests.get(url, timeout=20)
    resposta.raise_for_status()              # erro claro se a API responder 4xx ou 5xx
    return resposta.json()


def abrir_planilha(caminho):
    """Abre o histórico se existir; se não, cria com a linha de cabeçalhos."""
    if caminho.exists():
        livro = load_workbook(caminho)
        return livro, livro.active
    livro = Workbook()
    aba = livro.active
    aba.title = "Histórico"
    aba.append(COLUNAS)
    return livro, aba


def main():
    PLANILHA.parent.mkdir(exist_ok=True)
    agora = datetime.now()
    cotacoes = consultar(URL)
    livro, aba = abrir_planilha(PLANILHA)
    incluidas = 0
    for c in cotacoes.values():              # {"USDBRL": {...}}: interessa só o que está dentro
        compra, venda = float(c["bid"]), float(c["ask"])   # a API manda os números como texto
        variacao = float(c["pctChange"])
        aba.append([agora.date(), agora.strftime("%H:%M"), c["name"],
                    compra, venda, variacao, c["create_date"][:16]])
        linha = f"{c['code']}/{c['codein']}  compra R$ {compra:.4f}  venda R$ {venda:.4f}  ({variacao:+.2f} % no dia)"
        print(linha.replace(".", ","))       # vírgula decimal, como se escreve no Brasil
        incluidas += 1
    livro.save(PLANILHA)
    print(f"Pronto: {PLANILHA.name} atualizado · linhas novas: {incluidas} · "
          f"total no histórico: {aba.max_row - 1}")


if __name__ == "__main__":
    main()
