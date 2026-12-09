# 15-emails-personalizados.py — manda um e-mail por linha da planilha, com a carta anexada, pelo Gmail (modo teste primeiro)
import os
import re
import smtplib
import time
import unicodedata
from email.message import EmailMessage
from pathlib import Path
from openpyxl import load_workbook

BASE = Path(__file__).parent
DADOS = BASE / "exemplo" / "dados-cartas.xlsx"
CARTAS_PDF = BASE / "saidas" / "cartas-pdf"       # as do projeto 14
CARTAS_DOCX = BASE / "saidas" / "cartas"          # as do projeto 13, caso não haja PDF
ENVIAR = False                                     # False: mostra o que mandaria. True: manda de verdade.
PAUSA = 2                                          # segundos entre e-mails, para o Gmail não desconfiar

ASSUNTO = "Lembrete de saldo em aberto - {razao_social}"
CORPO = """Olá, {contato}!

Aqui é da Tecno Paulista Ltda. Segue anexa a carta com o detalhe do saldo em aberto
de {razao_social}, que até hoje é de R$ {divida}.

Se você já fez o pagamento, desconsidere este aviso. Em caso de dúvida, é só responder este e-mail.

Atenciosamente,
Financeiro - Tecno Paulista Ltda."""


def ler_env(caminho=BASE / ".env"):
    """Lê um arquivo .env (CHAVE=valor por linha) e soma às variáveis de ambiente."""
    if caminho.exists():
        for linha in caminho.read_text(encoding="utf-8").splitlines():
            if "=" in linha and not linha.startswith("#"):
                chave, valor = linha.split("=", 1)
                os.environ.setdefault(chave.strip(), valor.strip())
    return os.environ.get("GMAIL_USUARIO"), os.environ.get("GMAIL_SENHA")


def reais(valor):
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def nome_arquivo(texto):
    """A mesma do projeto 13: 'Conveniência 24' -> 'conveniencia-24', para achar a carta de cada cliente."""
    sem_acentos = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", sem_acentos.lower()).strip("-")


def buscar_anexo(razao_social):
    """Devolve o PDF da carta se existir; se não, o .docx; se não houver nada, None."""
    nome = f"carta-{nome_arquivo(razao_social)}"
    for pasta, extensao in ((CARTAS_PDF, ".pdf"), (CARTAS_DOCX, ".docx")):
        arquivo = pasta / (nome + extensao)
        if arquivo.exists():
            return arquivo
    return None


def montar_email(remetente, cliente, anexo):
    msg = EmailMessage()
    msg["From"] = remetente
    msg["To"] = cliente["email"]
    msg["Subject"] = ASSUNTO.format(**cliente)
    msg.set_content(CORPO.format(**cliente))
    tipo = "pdf" if anexo.suffix == ".pdf" else "vnd.openxmlformats-officedocument.wordprocessingml.document"
    msg.add_attachment(anexo.read_bytes(), maintype="application", subtype=tipo, filename=anexo.name)
    return msg


def ler_planilha(caminho):
    aba = load_workbook(caminho).active
    linhas = aba.iter_rows(values_only=True)
    cabecalhos = next(linhas)
    return [dict(zip(cabecalhos, linha)) for linha in linhas if linha[0]]


if __name__ == "__main__":
    usuario, senha = ler_env()
    if ENVIAR and not (usuario and senha):
        raise SystemExit("Faltam GMAIL_USUARIO e GMAIL_SENHA no .env (ou nas variáveis de ambiente).")
    remetente = usuario or "voce@gmail.com"
    clientes = ler_planilha(DADOS)
    enviados, sem_carta = 0, []
    smtp = None
    if ENVIAR:
        smtp = smtplib.SMTP("smtp.gmail.com", 587)
        smtp.starttls()                                 # a partir daqui, a conexão vai criptografada
        smtp.login(usuario, senha)                      # senha de app de 16 caracteres
    for cliente in clientes:
        cliente["divida"] = reais(cliente["divida"])
        anexo = buscar_anexo(cliente["razao_social"])
        if anexo is None:
            sem_carta.append(cliente["razao_social"])
            continue
        msg = montar_email(remetente, cliente, anexo)
        if ENVIAR:
            smtp.send_message(msg)
            time.sleep(PAUSA)
            print(f"  Enviado para {msg['To']}")
        else:
            print(f"  [TESTE] Para: {msg['To']}\n          Assunto: {msg['Subject']}\n          Anexo: {anexo.name}")
        enviados += 1
    if smtp:
        smtp.quit()
    modo = "enviados" if ENVIAR else "prontos para enviar (modo teste, nada foi mandado)"
    print(f"Pronto: {enviados} e-mails {modo}.")
    if sem_carta:
        print("Sem carta, não foi mandado:", ", ".join(sem_carta))
