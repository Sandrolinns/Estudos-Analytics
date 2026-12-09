from datetime import datetime, timedelta

DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]

compras = [("Geladeira", "15/03/2026", 365), ("Celular", "10/07/2026", 180),
           ("Fones de ouvido", "02/08/2026", 90)]

for produto, data_txt, dias_garantia in compras:
    compra = datetime.strptime(data_txt, "%d/%m/%Y")
    vence = compra + timedelta(days=dias_garantia)
    if vence.weekday() >= 5:                       # 5 = sábado, 6 = domingo
        vence = vence + timedelta(days=7 - vence.weekday())
        aviso = " (cai no fim de semana, passa para segunda)"
    else:
        aviso = ""
    print(f"{produto:<16} comprada em {compra.strftime('%d/%m/%Y')}, "
          f"garantia até {DIAS[vence.weekday()]}, {vence.strftime('%d/%m/%Y')}{aviso}")
