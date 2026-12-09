# fechamento.py — o fechamento do mês em um clique: consolida, limpa, extrai notas fiscais, monta o relatório, PDF e e-mail
import json
import os
import re
import shutil
import smtplib
import subprocess
import sys
from datetime import datetime
from email.message import EmailMessage
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from pypdf import PdfReader

BASE = Path(__file__).parent
CONFIG = json.loads((BASE / "config.json").read_text(encoding="utf-8"))
MES = CONFIG["mes"]                                   # "2026-03"
SAIDAS = BASE / CONFIG["saidas"]
CONSOLIDADO = SAIDAS / "consolidado.xlsx"
VENDAS_MES = SAIDAS / f"vendas-{MES}.xlsx"
NOTAS = SAIDAS / f"notas-fiscais-{MES}.xlsx"
RELATORIO = SAIDAS / f"relatorio-{MES}.xlsx"
PDF = RELATORIO.with_suffix(".pdf")
COLUNAS = ["Data", "Filial", "Vendedor", "Produto", "Quantidade", "Preço unitário", "Total"]


def reais(valor):
    """1234567.5 → 'R$ 1.234.567,50' (formato brasileiro)."""
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def passo(numero, texto):
    print(f"\n[{numero}/6] {texto}")


def precisa(caminho, etapa):
    """Checkpoint: se faltar o arquivo da etapa anterior, avisa e para."""
    if not caminho.exists():
        sys.exit(f"  Falta {caminho.name}: rode primeiro a etapa {etapa}.")


# ---------- Etapa 1: consolidar (projeto 5) ----------
def consolidar():
    passo(1, "Consolidar planilhas")
    partes = []
    for arquivo in sorted((BASE / CONFIG["pasta_vendas"]).glob("vendas-*.xlsx")):
        df = pd.read_excel(arquivo)
        if any(c not in df.columns for c in COLUNAS):
            print(f"  PULANDO {arquivo.name}: colunas diferentes")
            continue
        df = df[COLUNAS]
        df["Origem"] = arquivo.name
        partes.append(df)
    tudo = pd.concat(partes, ignore_index=True)
    quebrada = tudo["Data"].isna() | pd.to_numeric(tudo["Quantidade"], errors="coerce").isna()
    SAIDAS.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(CONSOLIDADO) as escritor:
        tudo[~quebrada].to_excel(escritor, sheet_name="Dados", index=False)
        tudo[quebrada].to_excel(escritor, sheet_name="Revisar", index=False)
    print(f"  OK: {len(partes)} planilhas, {len(tudo)} linhas ({quebrada.sum()} para revisar) → {CONSOLIDADO.name}")


# ---------- Etapa 2: limpar e filtrar o mês (projetos 6 e 7) ----------
def limpar_mes():
    passo(2, f"Limpar e ficar só com {MES}")
    precisa(CONSOLIDADO, 1)
    df = pd.read_excel(CONSOLIDADO, sheet_name="Dados")
    for col in ["Filial", "Vendedor", "Produto"]:
        df[col] = df[col].str.strip().str.title()
    df["Data"] = pd.to_datetime(df["Data"], format="mixed", dayfirst=True)
    df["Quantidade"] = pd.to_numeric(df["Quantidade"])
    sem_total = df["Total"].isna()
    df.loc[sem_total, "Total"] = df["Quantidade"] * df["Preço unitário"]
    df = df.drop_duplicates()
    mes = df[df["Data"].dt.strftime("%Y-%m") == MES].sort_values("Data")
    mes.to_excel(VENDAS_MES, index=False)
    print(f"  OK: {len(mes)} vendas do mês, {sem_total.sum()} totais completados → {VENDAS_MES.name}")


# ---------- Etapa 3: extrair notas fiscais (projeto 11) ----------
PADROES = {"Número": r"Nº (\d{3}\.\d{3}\.\d{3})", "Data": r"Data de emissão: (\d{2}/\d{2}/\d{4})",
           "Cliente": r"Cliente: (.+)", "CNPJ": r"CNPJ: (\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2})",
           "Total": r"TOTAL: R\$ ([\d.]+,\d{2})"}


def extrair_notas():
    passo(3, "Extrair dados das notas fiscais em PDF")
    linhas = []
    for pdf in sorted((BASE / CONFIG["pasta_notas"]).glob("*.pdf")):
        texto = "".join(p.extract_text() for p in PdfReader(pdf).pages)
        dados = {"Arquivo": pdf.name}
        for campo, padrao in PADROES.items():
            encontrado = re.search(padrao, texto)
            dados[campo] = encontrado.group(1).strip() if encontrado else None
        if dados["Total"]:
            dados["Total"] = float(dados["Total"].replace(".", "").replace(",", "."))
        if dados["Data"]:
            dados["Data"] = datetime.strptime(dados["Data"], "%d/%m/%Y")
        linhas.append(dados)
    todas = pd.DataFrame(linhas)
    do_mes = todas[todas["Data"].dt.strftime("%Y-%m") == MES]
    do_mes.to_excel(NOTAS, index=False)
    print(f"  OK: {len(todas)} PDF lidos, {len(do_mes)} notas fiscais de {MES}, "
          f"total {reais(do_mes['Total'].sum())} → {NOTAS.name}")


# ---------- Etapa 4: relatório com formato (projeto 8) ----------
AZUL = PatternFill("solid", fgColor="0B1F3A")
MOEDA = '"R$" #,##0'


def tabela_com_formato(aba, df, titulo):
    aba.append([titulo])
    aba["A1"].font = Font(bold=True, size=14)
    aba.append(list(df.columns))
    for celula in aba[2]:
        celula.font = Font(bold=True, color="FFFFFF")
        celula.fill = AZUL
        celula.alignment = Alignment(horizontal="center")
    for linha in df.itertuples(index=False):
        aba.append(list(linha))
    for i, col in enumerate(df.columns, start=1):
        letra = get_column_letter(i)
        aba.column_dimensions[letra].width = max(14, len(str(col)) + 4)
        if col in ("Total", "Ticket médio"):
            for celula in aba[letra][2:]:
                celula.number_format = MOEDA
    aba.freeze_panes = "A3"


def montar_relatorio():
    passo(4, "Montar o relatório com formato")
    precisa(VENDAS_MES, 2)
    precisa(NOTAS, 3)
    vendas = pd.read_excel(VENDAS_MES)
    notas = pd.read_excel(NOTAS)
    por_vendedor = (vendas.groupby("Vendedor").agg(Vendas=("Total", "size"), Total=("Total", "sum"))
                    .sort_values("Total", ascending=False).reset_index())
    por_vendedor["Ticket médio"] = (por_vendedor["Total"] / por_vendedor["Vendas"]).round(0)
    por_produto = (vendas.groupby("Produto").agg(Unidades=("Quantidade", "sum"), Total=("Total", "sum"))
                   .sort_values("Total", ascending=False).reset_index())
    livro = Workbook()
    resumo = livro.active
    resumo.title = "Resumo"
    dados = [("Mês", MES), ("Vendas registradas", len(vendas)), ("Total vendido", float(vendas["Total"].sum())),
             ("Ticket médio", float(vendas["Total"].mean())), ("Melhor vendedor", por_vendedor.iloc[0]["Vendedor"]),
             ("Notas fiscais emitidas", len(notas)), ("Total faturado", float(notas["Total"].sum()))]
    resumo.append([f"Fechamento do mês {MES}"])
    resumo["A1"].font = Font(bold=True, size=16)
    for rotulo, valor in dados:
        resumo.append([rotulo, valor])
        if isinstance(valor, float):                  # os valores em dinheiro vão com formato de moeda
            resumo.cell(resumo.max_row, 2).number_format = MOEDA
    resumo.column_dimensions["A"].width = 24
    resumo.column_dimensions["B"].width = 18
    tabela_com_formato(livro.create_sheet("Vendedores"), por_vendedor, "Vendas por vendedor")
    tabela_com_formato(livro.create_sheet("Produtos"), por_produto, "Vendas por produto")
    tabela_com_formato(livro.create_sheet("Notas fiscais"), notas, "Notas fiscais do mês")
    grafico = BarChart()
    grafico.title = "Total por vendedor"
    aba = livro["Vendedores"]
    grafico.add_data(Reference(aba, min_col=3, min_row=2, max_row=len(por_vendedor) + 2), titles_from_data=True)
    grafico.set_categories(Reference(aba, min_col=1, min_row=3, max_row=len(por_vendedor) + 2))
    aba.add_chart(grafico, "F2")
    livro.save(RELATORIO)
    print(f"  OK: {RELATORIO.name} (Resumo, Vendedores, Produtos, Notas fiscais + gráfico)")


# ---------- Etapa 5: para PDF com o LibreOffice (projeto 14) ----------
def para_pdf():
    passo(5, "Converter o relatório para PDF")
    precisa(RELATORIO, 4)
    caminho = CONFIG["libreoffice"]                    # "soffice" se estiver no PATH, ou o caminho completo
    soffice = shutil.which(caminho) or (caminho if Path(caminho).exists() else None)
    if soffice is None:
        print("  AVISO: não encontrei o LibreOffice; pulo o PDF e o e-mail vai levar o Excel.")
        return
    subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(SAIDAS), str(RELATORIO)],
                   check=True, capture_output=True, timeout=120)
    print(f"  OK: {PDF.name}")


# ---------- Etapa 6: mandar por e-mail (projeto 15) ----------
def ler_senha():
    """GMAIL_SENHA do .env (como no projeto 15) ou das variáveis de ambiente. Para se não estiver lá."""
    env = BASE / ".env"
    if env.exists():
        for linha in env.read_text(encoding="utf-8").splitlines():
            if "=" in linha and not linha.startswith("#"):
                chave, valor = linha.split("=", 1)
                os.environ.setdefault(chave.strip(), valor.strip())
    senha = os.environ.get("GMAIL_SENHA")
    if not senha:
        sys.exit("  Falta GMAIL_SENHA no .env: não consigo mandar o e-mail (ponha enviar=false para testar).")
    return senha


def mandar_email():
    passo(6, "Mandar o relatório por e-mail")
    precisa(RELATORIO, 4)
    anexo = PDF if PDF.exists() else RELATORIO
    cfg = CONFIG["email"]
    msg = EmailMessage()
    msg["From"], msg["To"] = cfg["de"], ", ".join(cfg["para"])
    msg["Subject"] = cfg["assunto"].format(mes=MES)
    msg.set_content(cfg["corpo"].format(mes=MES))
    msg.add_attachment(anexo.read_bytes(), maintype="application", subtype="octet-stream", filename=anexo.name)
    if not cfg["enviar"]:
        print(f"  MODO TESTE (enviar=false): nada é mandado.\n  Para: {msg['To']}\n  Assunto: {msg['Subject']}"
              f"\n  Anexo: {anexo.name} ({anexo.stat().st_size // 1024} KB)")
        return
    senha = ler_senha()                               # senha de app, nunca no código
    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.starttls()
        smtp.login(cfg["de"], senha)
        smtp.send_message(msg)
    print(f"  OK: enviado para {msg['To']}")


ETAPAS = {"1": consolidar, "2": limpar_mes, "3": extrair_notas,
          "4": montar_relatorio, "5": para_pdf, "6": mandar_email}
MENU = """
FECHAMENTO DO MÊS — {mes}
  1 Consolidar planilhas      4 Montar relatório
  2 Limpar e filtrar o mês    5 Converter para PDF
  3 Extrair notas fiscais     6 Mandar por e-mail
  t Tudo em sequência         s Sair"""


def executar(opcao):
    if opcao == "t":
        for etapa in ETAPAS.values():
            etapa()
        print("\nFechamento completo.")
    elif opcao in ETAPAS:
        ETAPAS[opcao]()
    else:
        print("  Opção desconhecida.")


if __name__ == "__main__":
    if len(sys.argv) > 1:                              # python fechamento.py t  → sem menu, para agendar
        executar(sys.argv[1])
        sys.exit(0)
    while True:
        print(MENU.format(mes=MES))
        opcao = input("O que eu faço? ").strip().lower()
        if opcao == "s":
            break
        try:
            executar(opcao)
        except SystemExit as aviso:                    # um checkpoint que falhou volta ao menu
            print(aviso)
