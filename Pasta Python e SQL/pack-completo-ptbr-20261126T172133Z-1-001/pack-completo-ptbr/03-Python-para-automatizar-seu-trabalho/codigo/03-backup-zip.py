# backup_zip.py — compacta uma pasta em backup_AAAA-MM-DD_HHMMSS.zip e guarda só as últimas cópias
from pathlib import Path
from datetime import datetime
import zipfile

ORIGEM = Path(__file__).parent / "exemplo" / "desorganizada"   # a pasta que você quer proteger
DESTINO = Path(__file__).parent / "backups"                     # melhor em outro disco ou numa pasta da nuvem
MANTER = 7                                                      # quantas cópias ficam

DESTINO.mkdir(parents=True, exist_ok=True)
nome = f"backup_{datetime.now():%Y-%m-%d_%H%M%S}.zip"
caminho_zip = DESTINO / nome

quantidade = 0
with zipfile.ZipFile(caminho_zip, "w", zipfile.ZIP_DEFLATED) as zf:
    for arquivo in ORIGEM.rglob("*"):
        if arquivo.is_file():
            zf.write(arquivo, arquivo.relative_to(ORIGEM))   # dentro do zip vai o caminho relativo, não C:\...
            quantidade += 1
kb = caminho_zip.stat().st_size / 1024
print(f"Criado {nome}: {quantidade} arquivos, {kb:.0f} KB")

copias = sorted(DESTINO.glob("backup_*.zip"))   # o nome começa com a data: ordenar = ordenar por data
for antiga in copias[:-MANTER]:
    antiga.unlink()
    print(f"Apagada a cópia antiga {antiga.name}")
print(f"Cópias guardadas em {DESTINO.name}/: {min(len(copias), MANTER)}")
