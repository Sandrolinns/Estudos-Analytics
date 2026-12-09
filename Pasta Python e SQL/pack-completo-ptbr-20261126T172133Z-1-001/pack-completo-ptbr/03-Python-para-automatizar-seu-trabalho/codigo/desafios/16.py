# desafio-16.py — mantém um registro recebidos.csv de cada planilha baixada; se rodar duas vezes, não anota de novo
import csv
import email
import sys
from datetime import datetime
from email import policy
from importlib import import_module
from pathlib import Path

BASE = Path(__file__).parent
sys.path.insert(0, str(BASE))
p16 = import_module("16-ler-caixa-de-entrada")        # reaproveitamos salvar_planilhas, criar_email_exemplo etc.

REGISTRO = BASE / "saidas" / "anexos" / "recebidos.csv"
COLUNAS = ["data", "remetente", "assunto", "arquivo", "kb"]


def ja_registrados():
    """Devolve o conjunto de nomes de arquivo que já estão no registro."""
    if not REGISTRO.exists():
        return set()
    with open(REGISTRO, encoding="utf-8", newline="") as f:
        return {linha["arquivo"] for linha in csv.DictReader(f)}


def registrar(msg, salvos):
    novo = not REGISTRO.exists()
    with open(REGISTRO, "a", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=COLUNAS)
        if novo:
            escritor.writeheader()
        for arquivo in salvos:
            escritor.writerow({"data": datetime.now().strftime("%Y-%m-%d %H:%M"), "remetente": msg["From"],
                               "assunto": msg["Subject"], "arquivo": arquivo.name, "kb": arquivo.stat().st_size // 1024})


if __name__ == "__main__":
    p16.DESTINO.mkdir(parents=True, exist_ok=True)
    if not p16.EMAIL_EXEMPLO.exists():
        p16.criar_email_exemplo()
    msg = email.message_from_bytes(p16.EMAIL_EXEMPLO.read_bytes(), policy=policy.default)
    vistos = ja_registrados()
    salvos = [a for a in p16.salvar_planilhas(msg) if a.name not in vistos]
    if salvos:
        registrar(msg, salvos)
    print(f"Novas: {len(salvos)} · já registradas: {len(vistos)} · registro: {REGISTRO.name}")
