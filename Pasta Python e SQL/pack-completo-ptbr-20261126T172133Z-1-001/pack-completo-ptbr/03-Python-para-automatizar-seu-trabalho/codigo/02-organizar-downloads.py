# organizar_downloads.py — move cada arquivo para Categoria/AAAA-MM/ e apaga os duplicados exatos
from pathlib import Path
from datetime import datetime
import hashlib
import shutil

DOWNLOADS = Path(__file__).parent / "exemplo" / "desorganizada"   # a sua pasta de verdade: Path.home() / "Downloads"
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
    """Resumo SHA-256 do conteúdo: dois arquivos iguais dão a mesma impressão digital."""
    h = hashlib.sha256()
    with open(arquivo, "rb") as f:
        for bloco in iter(lambda: f.read(1024 * 1024), b""):   # de 1 em 1 MB, não carrega um vídeo inteiro
            h.update(bloco)
    return h.hexdigest()


vistos = {}   # impressão digital -> primeiro arquivo com esse conteúdo
movidos = duplicados = 0
# os nomes curtos primeiro: "relatório.pdf" é processado antes de "relatório (2).pdf" e é o que fica
for arquivo in sorted(DOWNLOADS.iterdir(), key=lambda p: (len(p.name), p.name)):
    if not arquivo.is_file() or arquivo.suffix in (".crdownload", ".part", ".tmp"):
        continue                                  # pastas e downloads pela metade
    h = impressao_digital(arquivo)
    if h in vistos:
        print(f"DUPLICADO {arquivo.name:26} = {vistos[h]} -> apagado")
        arquivo.unlink()
        duplicados += 1
        continue
    vistos[h] = arquivo.name
    mes = datetime.fromtimestamp(arquivo.stat().st_mtime).strftime("%Y-%m")
    destino = DOWNLOADS / categoria(arquivo) / mes
    destino.mkdir(parents=True, exist_ok=True)
    final = destino / arquivo.name
    if final.exists():                            # mesmo nome, conteúdo diferente: não sobrescrever
        final = destino / f"{arquivo.stem}-{int(arquivo.stat().st_mtime)}{arquivo.suffix}"
    shutil.move(arquivo, final)
    print(f"{arquivo.name:36} -> {categoria(arquivo)}/{mes}/")
    movidos += 1

print(f"\nPronto: {movidos} arquivos organizados, {duplicados} duplicados apagados")
