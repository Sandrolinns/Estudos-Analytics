# tarefa_diaria.py — roda outro script, guarda tudo num .log e mostra o que colar no Agendador de Tarefas
import logging
import subprocess
import sys
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent               # resolve(): o caminho completo, para o Agendador
SCRIPT = BASE / "17-dolar-para-planilha.py"          # o script que você quer que rode sozinho
LOG = BASE / "saidas" / "tarefas.log"

LOG.parent.mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)-7s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[logging.FileHandler(LOG, encoding="utf-8"),
              logging.StreamHandler()],          # também na tela, caso você rode à mão
)


def mostrar_onde():
    """Imprime os três dados que o Agendador de Tarefas / cron pede."""
    print("Programa/script   :", sys.executable)
    print("Argumentos        :", Path(__file__).name)
    print("Iniciar em        :", BASE)
    print("Linha para o cron :", f'0 8 * * 1-5 cd "{BASE}" && "{sys.executable}" {Path(__file__).name}')


def executar(script):
    inicio = time.time()
    logging.info("Início: %s", script.name)
    resultado = subprocess.run([sys.executable, str(script)], cwd=BASE,
                               capture_output=True, text=True, encoding="utf-8")
    for linha in resultado.stdout.splitlines():
        logging.info("  %s", linha)
    if resultado.returncode == 0:
        logging.info("OK em %.1f s", time.time() - inicio)
    else:
        linhas_erro = resultado.stderr.strip().splitlines()
        ultima = linhas_erro[-1] if linhas_erro else "sem detalhe"
        logging.error("FALHOU (código %s): %s", resultado.returncode, ultima)
    return resultado.returncode


if __name__ == "__main__":
    if "--onde" in sys.argv:
        mostrar_onde()
        sys.exit(0)
    script = Path(sys.argv[1]) if len(sys.argv) > 1 else SCRIPT
    if not script.is_absolute():
        script = BASE / script
    sys.exit(executar(script))
