import math

def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def para_minutos(hora):
    horas, minutos = hora.split(":")
    return int(horas) * 60 + int(minutos)

class Veiculo:
    def __init__(self, placa, entrada):
        self.placa = placa
        self.entrada = para_minutos(entrada)

class Estacionamento:
    def __init__(self, tarifa_hora):
        self.tarifa_hora = tarifa_hora
        self.dentro = {}

    def entrar(self, placa, hora):
        if placa in self.dentro:
            raise ValueError(f"{placa} já está lá dentro")
        self.dentro[placa] = Veiculo(placa, hora)
        print(f"{hora} entra {placa}")

    def sair(self, placa, hora):
        if placa not in self.dentro:
            raise ValueError(f"{placa} não está no estacionamento")
        veiculo = self.dentro.pop(placa)
        minutos = para_minutos(hora) - veiculo.entrada
        horas = math.ceil(minutos / 60)
        valor = horas * self.tarifa_hora
        print(f"{hora} sai {placa}: {minutos} min, cobra {horas} h = {reais(valor)}")
        return valor

estacionamento = Estacionamento(10)
movimentos = [("entra", "RIO2A18", "08:10"), ("entra", "ABC1234", "08:45"), ("sai", "RIO2A18", "09:05"),
              ("sai", "XYZ9999", "09:30"), ("sai", "ABC1234", "11:50"), ("entra", "RIO2A18", "12:00")]
caixa = 0
for tipo, placa, hora in movimentos:
    try:
        if tipo == "entra":
            estacionamento.entrar(placa, hora)
        else:
            caixa += estacionamento.sair(placa, hora)
    except ValueError as erro:
        print(f"{hora} ERRO: {erro}")
print(f"Caixa: {reais(caixa)}. Lá dentro: {list(estacionamento.dentro)}")
