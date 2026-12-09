# desafio-15.py — no modo teste salva cada e-mail como .eml para ver no seu programa de e-mail, e manda cópia oculta ao Financeiro
import sys
from importlib import import_module
from pathlib import Path

BASE = Path(__file__).parent
sys.path.insert(0, str(BASE))
p15 = import_module("15-emails-personalizados")      # reaproveitamos ler_planilha, buscar_anexo, montar_email e reais

COPIA_OCULTA = "financeiro@tecnopaulista.com.br"
PREVIA = BASE / "saidas" / "emails-teste"

PREVIA.mkdir(parents=True, exist_ok=True)
salvos = 0
for cliente in p15.ler_planilha(p15.DADOS):
    cliente["divida"] = p15.reais(cliente["divida"])
    anexo = p15.buscar_anexo(cliente["razao_social"])
    if anexo is None:
        continue
    msg = p15.montar_email("voce@gmail.com", cliente, anexo)
    msg["Bcc"] = COPIA_OCULTA                            # cópia oculta: o cliente não vê, o Gmail manda mesmo assim
    arquivo = PREVIA / anexo.with_suffix(".eml").name
    arquivo.write_bytes(bytes(msg))                      # um .eml é o e-mail exatamente como viajaria, abre com clique duplo
    salvos += 1
    print(f"  {arquivo.name}  ({arquivo.stat().st_size // 1024} KB, Bcc: {COPIA_OCULTA})")
print(f"Pronto: {salvos} prévias em {PREVIA.name}/. Abra uma com clique duplo antes de pôr ENVIAR = True.")
