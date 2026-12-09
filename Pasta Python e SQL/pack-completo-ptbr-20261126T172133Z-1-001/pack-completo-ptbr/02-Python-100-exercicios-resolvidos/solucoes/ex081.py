def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

class Produto:
    def __init__(self, nome, preco_sem_imposto, icms=18):
        self.nome = nome
        self.preco_sem_imposto = preco_sem_imposto
        self.icms = icms

    def preco_final(self):
        return self.preco_sem_imposto * (1 + self.icms / 100)

    def __str__(self):
        aliquota = f"ICMS {self.icms:g}%"
        return (f"{self.nome:<22}{reais(self.preco_sem_imposto):>13}"
                f"  {aliquota:<9}{reais(self.preco_final()):>13}")

lista = [Produto("Furadeira 500 W", 274), Produto("Café 500 g", 18.90),
         Produto("Farinha de trigo 1 kg", 5.49, 7), Produto("Arroz 5 kg", 27.90, 7)]
for produto in lista:
    print(produto)
print(f"Total com ICMS: {reais(sum(p.preco_final() for p in lista))}")
