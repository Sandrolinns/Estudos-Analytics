# Capítulo 12 — Exemplo: A classe `Gasto` completa e uma lista de gastos

class Gasto:
    """Um gasto pontual: quando, em quê, quanto e uma descrição."""

    def __init__(self, data, categoria, valor, descricao):
        self.data = data                # texto "AAAA-MM-DD"
        self.categoria = categoria
        self.valor = valor
        self.descricao = descricao

    def e_do_mes(self, mes):
        """True se o gasto pertence ao mês indicado como "AAAA-MM"."""
        return self.data.startswith(mes)

    def __str__(self):
        return f"{self.data}  {self.categoria:<10} R$ {self.valor:>9,.2f}  {self.descricao}"

gastos = [
    Gasto("2026-08-28", "comida", 1290, "Compra quinzenal"),
    Gasto("2026-09-03", "transporte", 250, "Gasolina para Campinas"),
    Gasto("2026-09-05", "comida", 1380.50, "Compra do mês"),
    Gasto("2026-09-12", "lazer", 180, "Jantar de aniversário"),
]

total = 0
for gasto in gastos:
    if gasto.e_do_mes("2026-09"):
        print(gasto)
        total += gasto.valor
print(f"Total de setembro: R$ {total:,.2f}")
