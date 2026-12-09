def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

class Funcionario:
    def __init__(self, nome, cargo):
        self.nome = nome
        self.cargo = cargo

    def salario(self):
        return 0

    def __str__(self):
        return f"{self.nome:<10}{self.cargo:<12}{reais(self.salario()):>14}"

class Mensalista(Funcionario):
    def __init__(self, nome, cargo, base, assiduidade=True):
        super().__init__(nome, cargo)
        self.base = base
        self.assiduidade = assiduidade

    def salario(self):
        premio = self.base * 0.10 if self.assiduidade else 0
        return self.base + premio

class Horista(Funcionario):
    def __init__(self, nome, cargo, valor_hora, horas):
        super().__init__(nome, cargo)
        self.valor_hora = valor_hora
        self.horas = horas

    def salario(self):
        normais = min(self.horas, 220)
        extras = self.horas - normais
        return normais * self.valor_hora + extras * self.valor_hora * 1.5

equipe = [Mensalista("Rosa", "padeira", 3600), Mensalista("Diego", "caixa", 2600, False),
          Horista("Naldo", "ajudante", 17, 232), Horista("Flor", "entregadora", 15.20, 96)]
for funcionario in equipe:
    print(funcionario)
print(f"{'Total a pagar':<22}{reais(sum(f.salario() for f in equipe)):>14}")
