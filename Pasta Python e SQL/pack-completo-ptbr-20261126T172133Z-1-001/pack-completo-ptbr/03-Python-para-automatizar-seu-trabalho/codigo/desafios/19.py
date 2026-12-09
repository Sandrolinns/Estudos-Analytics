# desafio-19.py — lê o tarefas.log e avisa se a última execução OK tem mais de 24 horas
from datetime import datetime, timedelta
from pathlib import Path

BASE = Path(__file__).resolve().parent
LOG = BASE / "saidas" / "tarefas.log"
MAXIMO = timedelta(hours=24)


def main():
    if not LOG.exists():
        print("Ainda não há log: a tarefa nunca rodou.")
        return
    ultimo_ok = ultimo_erro = None
    for linha in LOG.read_text(encoding="utf-8").splitlines():
        data = datetime.strptime(linha[:19], "%Y-%m-%d %H:%M:%S")
        if " INFO    OK " in linha:
            ultimo_ok = data
        elif " ERROR " in linha:
            ultimo_erro = (data, linha[28:])
    print("Última execução OK :", ultimo_ok.strftime("%d/%m %H:%M") if ultimo_ok else "nunca")
    if ultimo_erro:
        print("Último erro        :", ultimo_erro[0].strftime("%d/%m %H:%M"), "·", ultimo_erro[1][:60])
    if ultimo_ok is None or datetime.now() - ultimo_ok > MAXIMO:
        print("ATENÇÃO: faz mais de 24 h que a tarefa não termina bem. Confira o Agendador de Tarefas.")
    else:
        print("Tudo em ordem.")


if __name__ == "__main__":
    main()
