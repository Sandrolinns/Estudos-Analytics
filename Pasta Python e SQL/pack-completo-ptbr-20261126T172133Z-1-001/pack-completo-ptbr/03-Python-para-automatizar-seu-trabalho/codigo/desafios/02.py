# desafio-02.py — organizar_downloads.py, mas os duplicados vão para _duplicados/ e o espaço liberado é informado
from pathlib import Path
from datetime import datetime
import hashlib
import shutil

DOWNLOADS = Path(__file__).parent / "exemplo" / "desorganizada"
QUARENTENA = DOWNLOADS / "_duplicados"           # NOVO: os repetidos vêm para cá, por via das dúvidas
CATEGORIAS = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".heic", ".webp"],
    "Documentos": [".pdf", ".docx", ".doc", ".txt", ".pptx"],
    "Planilhas": [".xlsx", ".xls", ".csv"],
    "Instaladores": [".exe", ".msi", ".dmg"],
    "Compactados": [".zip", ".rar", ".7z"],
    "Audio e video": [".mp3", ".mp4", ".mov", ".wav"],
}


def categoria(arquivo):
    for nome, extensoes in CATEGORIAS.items():
        if arquivo.suffix.lower() in extensoes:
            return nome
    return "Outros"


def impressao_digital(arquivo):
    h = hashlib.sha256()
    with open(arquivo, "rb") as f:
        for bloco in iter(lambda: f.read(1024 * 1024), b""):
            h.update(bloco)
    return h.hexdigest()


vistos = {}
movidos = duplicados = 0
liberado = 0                                     # NOVO: bytes que os duplicados ocupavam
for arquivo in sorted(DOWNLOADS.iterdir(), key=lambda p: (len(p.name), p.name)):
    if not arquivo.is_file() or arquivo.suffix in (".crdownload", ".part", ".tmp"):
        continue
    h = impressao_digital(arquivo)
    if h in vistos:
        liberado += arquivo.stat().st_size       # NOVO: medir antes de mover
        QUARENTENA.mkdir(exist_ok=True)
        shutil.move(arquivo, QUARENTENA / arquivo.name)   # NOVO: mover em vez de apagar
        print(f"DUPLICADO {arquivo.name:26} = {vistos[h]} -> _duplicados/")
        duplicados += 1
        continue
    vistos[h] = arquivo.name
    mes = datetime.fromtimestamp(arquivo.stat().st_mtime).strftime("%Y-%m")
    destino = DOWNLOADS / categoria(arquivo) / mes
    destino.mkdir(parents=True, exist_ok=True)
    final = destino / arquivo.name
    if final.exists():
        final = destino / f"{arquivo.stem}-{int(arquivo.stat().st_mtime)}{arquivo.suffix}"
    shutil.move(arquivo, final)
    movidos += 1

mb = liberado / 1024 / 1024                      # NOVO: os exemplos pesam bytes; nos seus Downloads vão ser MB
print(f"\nPronto: {movidos} arquivos organizados, {duplicados} duplicados em _duplicados/ "
      f"({liberado:,} bytes = {mb:.1f} MB que você pode apagar)")
