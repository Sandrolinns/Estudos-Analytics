# desafio-03.py — backup_zip.py, mas só com os arquivos modificados nos últimos DIAS dias
from pathlib import Path
from datetime import datetime, timedelta   # NOVO: timedelta
import zipfile

ORIGEM = Path(__file__).parent / "exemplo" / "desorganizada"
DESTINO = Path(__file__).parent / "backups"
MANTER = 7
DIAS = 7                                                      # NOVO

DESTINO.mkdir(parents=True, exist_ok=True)
nome = f"semanal_{datetime.now():%Y-%m-%d_%H%M%S}.zip"        # NOVO: outro prefixo, não se mistura com o diário
caminho_zip = DESTINO / nome
limite = datetime.now() - timedelta(days=DIAS)                # NOVO: tudo o que for anterior a isto fica de fora

quantidade = pulados = 0
with zipfile.ZipFile(caminho_zip, "w", zipfile.ZIP_DEFLATED) as zf:
    for arquivo in ORIGEM.rglob("*"):
        if not arquivo.is_file():
            continue
        modificado = datetime.fromtimestamp(arquivo.stat().st_mtime)   # NOVO
        if modificado < limite:                                        # NOVO
            pulados += 1
            continue
        zf.write(arquivo, arquivo.relative_to(ORIGEM))
        quantidade += 1
kb = caminho_zip.stat().st_size / 1024
print(f"Criado {nome}: {quantidade} arquivos modificados desde {limite:%d/%m/%Y} "
      f"({pulados} sem mudanças, não entram), {kb:.0f} KB")

copias = sorted(DESTINO.glob("semanal_*.zip"))
for antiga in copias[:-MANTER]:
    antiga.unlink()
    print(f"Apagada a cópia antiga {antiga.name}")
print(f"Cópias guardadas em {DESTINO.name}/: {min(len(copias), MANTER)}")
