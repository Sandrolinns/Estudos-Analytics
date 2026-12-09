arquivos = ["IMG_20260914_183022.jpg", "VID_20260102_091500.mp4",
            "IMG_20251225_234510.jpg", "print_da_tela.png"]

for nome in arquivos:
    if nome.startswith("IMG_"):
        tipo = "foto"
    elif nome.startswith("VID_"):
        tipo = "vídeo"
    else:
        print(f"{nome}: não é do celular, ignorado")
        continue
    ano = nome[4:8]
    mes = nome[8:10]
    dia = nome[10:12]
    hora = nome[13:15]
    minutos = nome[15:17]
    extensao = nome[nome.rfind(".") + 1:]
    print(f"{nome}: {tipo} de {dia}/{mes}/{ano} às {hora}:{minutos} ({extensao})")
