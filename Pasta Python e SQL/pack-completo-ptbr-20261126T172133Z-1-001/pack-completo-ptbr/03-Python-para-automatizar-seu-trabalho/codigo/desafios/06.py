# desafio-06.py — limpa clientes-antigo.csv (latin-1, ponto e vírgula) e salva em UTF-8 com o CNPJ só com dígitos
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
ENTRADA = BASE / "exemplo" / "clientes-antigo.csv"
SAIDA = BASE / "saidas" / "clientes-limpo.csv"

df = pd.read_csv(ENTRADA, sep=";", encoding="latin-1")
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]   # "RAZAO SOCIAL" → "razao_social"
df["cnpj"] = df["cnpj"].str.replace(r"\D", "", regex=True)               # "12.345.678/0001-95" → "12345678000195"
df["email"] = df["email"].str.strip().str.lower()
df["contato"] = df["contato"].str.strip().str.title()

errados = df[df["cnpj"].str.len() != 14]
print(f"{len(df)} clientes · CNPJ com tamanho diferente de 14: {len(errados)}")
print(df[["cnpj", "razao_social", "email"]].head(3).to_string(index=False))
SAIDA.parent.mkdir(exist_ok=True)
df.to_csv(SAIDA, index=False, encoding="utf-8")
print(f"Pronto: {SAIDA.name}")
