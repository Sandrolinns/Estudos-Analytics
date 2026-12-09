def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

class CartaoTransporte:
    def __init__(self, numero, saldo=0):
        self.numero = numero
        self.saldo = saldo
        self.viagens = 0

    def recarregar(self, valor):
        self.saldo += valor
        print(f"Recarga de {reais(valor)}. Saldo: {reais(self.saldo)}")

    def viajar(self, tarifa):
        if self.saldo < tarifa:
            print(f"Saldo insuficiente: você tem {reais(self.saldo)} e a passagem custa {reais(tarifa)}")
            return False
        self.saldo -= tarifa
        self.viagens += 1
        print(f"Viagem OK. Saldo: {reais(self.saldo)}")
        return True

    def __str__(self):
        return f"Cartão {self.numero}: {self.viagens} viagens, saldo {reais(self.saldo)}"

cartao = CartaoTransporte("6061 2680 1234 5678", 2)
cartao.viajar(5)
cartao.recarregar(10)
cartao.viajar(5)
cartao.viajar(5)
cartao.viajar(5)
print(cartao)
