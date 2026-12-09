def validar_placa(texto):
    """Devolve a placa normalizada ou lança ValueError."""
    placa = texto.replace(" ", "").replace("-", "").upper()
    antiga = len(placa) == 7 and placa[:3].isalpha() and placa[3:].isdigit()
    mercosul = (len(placa) == 7 and placa[:3].isalpha() and placa[3].isdigit()
                and placa[4].isalpha() and placa[5:].isdigit())
    if antiga or mercosul:
        return placa
    raise ValueError(f"'{texto}' não é uma placa válida (formato ABC1234 ou ABC1D23)")

while True:
    try:
        placa = validar_placa(input("Placa do veículo: "))
        break
    except ValueError as erro:
        print(erro)

print(f"Entrou no estacionamento: {placa}")
