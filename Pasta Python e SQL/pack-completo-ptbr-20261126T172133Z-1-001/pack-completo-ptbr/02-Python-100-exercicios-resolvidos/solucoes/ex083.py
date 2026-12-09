import math

class Comodo:
    def __init__(self, nome, largura, comprimento, altura=2.6):
        self.nome = nome
        self.largura = largura
        self.comprimento = comprimento
        self.altura = altura

    def area_paredes(self):
        return 2 * (self.largura + self.comprimento) * self.altura

    def litros(self, demaos=2, rendimento=10):
        return self.area_paredes() * demaos / rendimento

    def galoes(self, tamanho=3.6):
        return math.ceil(self.litros() / tamanho)

    def __str__(self):
        return (f"{self.nome}: {self.area_paredes():.1f} m2 de parede, "
                f"{self.litros():.1f} L, {self.galoes()} galão(ões) de 3.6 L")

casa = [Comodo("Sala", 5, 4), Comodo("Quarto", 3.5, 3), Comodo("Cozinha", 3, 2.5, 2.4)]
for comodo in casa:
    print(comodo)
print("Galões no total:", sum(c.galoes() for c in casa))
