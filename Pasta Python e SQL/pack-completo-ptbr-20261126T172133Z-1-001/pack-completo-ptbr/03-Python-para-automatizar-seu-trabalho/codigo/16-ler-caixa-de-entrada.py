# 16-ler-caixa-de-entrada.py — baixa as planilhas anexadas aos e-mails não lidos do seu Gmail para uma pasta com a data de hoje
import email
import imaplib
import os
from datetime import date
from email import policy
from email.message import EmailMessage
from email.utils import parseaddr
from pathlib import Path

BASE = Path(__file__).parent
DESTINO = BASE / "saidas" / "anexos" / date.today().isoformat()     # saidas/anexos/2026-10-02/
EXTENSOES = {".xlsx", ".xls", ".csv"}                               # quais anexos interessam
BUSCAR = "UNSEEN"                                                   # só e-mails não lidos; veja «Adapte»
MARCAR_LIDO = True                                                  # marcar como lido o e-mail que tinha planilha
EMAIL_EXEMPLO = BASE / "saidas" / "email-exemplo.eml"               # para o modo teste, sem conta


def ler_env(caminho=BASE / ".env"):
    """A mesma do projeto 15: carrega CHAVE=valor do .env nas variáveis de ambiente."""
    if caminho.exists():
        for linha in caminho.read_text(encoding="utf-8").splitlines():
            if "=" in linha and not linha.startswith("#"):
                chave, valor = linha.split("=", 1)
                os.environ.setdefault(chave.strip(), valor.strip())
    return os.environ.get("GMAIL_USUARIO"), os.environ.get("GMAIL_SENHA")


def salvar_planilhas(msg):
    """Salva em DESTINO os anexos do e-mail que forem planilhas. Devolve os caminhos salvos."""
    quem = parseaddr(msg["From"])[1].split("@")[0]           # 'Filial Campinas <campinas@x.com>' -> 'campinas'
    salvos = []
    for parte in msg.iter_attachments():
        nome = parte.get_filename()
        if not nome or Path(nome).suffix.lower() not in EXTENSOES:
            continue
        destino = DESTINO / f"{quem}_{nome}"                  # o remetente na frente: duas filiais, dois arquivos
        destino.write_bytes(parte.get_payload(decode=True))
        salvos.append(destino)
    return salvos


def processar(msg):
    salvos = salvar_planilhas(msg)
    print(f"  De: {msg['From']}\n     Assunto: {msg['Subject']}")
    for arquivo in salvos:
        print(f"     -> {arquivo.name} ({arquivo.stat().st_size // 1024} KB)")
    if not salvos:
        print("     (sem planilhas anexadas)")
    return salvos


def do_gmail(usuario, senha):
    todos = []
    with imaplib.IMAP4_SSL("imap.gmail.com", 993) as imap:
        imap.login(usuario, senha)
        imap.select("INBOX")
        _, dados = imap.search(None, BUSCAR)
        ids = dados[0].split()
        print(f"{len(ids)} e-mails que atendem a '{BUSCAR}'")
        for numero in ids:
            _, partes = imap.fetch(numero, "(BODY.PEEK[])")     # PEEK: baixar não marca como lido
            msg = email.message_from_bytes(partes[0][1], policy=policy.default)
            salvos = processar(msg)
            if salvos and MARCAR_LIDO:
                imap.store(numero, "+FLAGS", "\\Seen")
            todos += salvos
    return todos


def criar_email_exemplo():
    """Monta um e-mail como o que uma filial mandaria, com uma planilha e um PDF anexados, e salva como .eml."""
    msg = EmailMessage()
    msg["From"] = "Filial Campinas <campinas@tecnopaulista.com.br>"
    msg["To"] = "voce@gmail.com"
    msg["Subject"] = "Vendas de março - Campinas"
    msg.set_content("Olá, segue a planilha de março. Abraço.")
    planilha = BASE / "exemplo" / "vendas" / "vendas-2026-03.xlsx"
    msg.add_attachment(planilha.read_bytes(), maintype="application",
                       subtype="vnd.openxmlformats-officedocument.spreadsheetml.sheet", filename=planilha.name)
    nota = BASE / "exemplo" / "notas-fiscais" / "nota-fiscal-000000003.pdf"
    msg.add_attachment(nota.read_bytes(), maintype="application", subtype="pdf", filename=nota.name)
    EMAIL_EXEMPLO.parent.mkdir(parents=True, exist_ok=True)
    EMAIL_EXEMPLO.write_bytes(bytes(msg))


if __name__ == "__main__":
    usuario, senha = ler_env()
    DESTINO.mkdir(parents=True, exist_ok=True)
    if usuario and senha:
        salvos = do_gmail(usuario, senha)
    else:
        print("Sem GMAIL_USUARIO/GMAIL_SENHA no .env: modo teste com um e-mail de exemplo.")
        if not EMAIL_EXEMPLO.exists():
            criar_email_exemplo()
        msg = email.message_from_bytes(EMAIL_EXEMPLO.read_bytes(), policy=policy.default)
        salvos = processar(msg)
    print(f"Pronto: {len(salvos)} planilhas em {DESTINO.relative_to(BASE).as_posix()}/")
