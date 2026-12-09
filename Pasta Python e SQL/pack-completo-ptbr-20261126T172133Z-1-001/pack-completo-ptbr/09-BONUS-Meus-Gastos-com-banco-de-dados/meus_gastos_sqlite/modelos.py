# modelos.py — a classe Gasto e as categorias permitidas
CATEGORIAS = ["comida", "transporte", "casa", "lazer", "saude", "outros"]


class Gasto:
    def __init__(self, data, categoria, valor, descricao, id=None):
        self.data = data                # texto "AAAA-MM-DD"
        self.categoria = categoria      # uma de CATEGORIAS
        self.valor = valor              # float maior que zero
        self.descricao = descricao
        self.id = id                    # o banco atribui ao salvar

    def e_do_mes(self, mes):
        """mes vem como "AAAA-MM", por exemplo "2026-09"."""
        return self.data.startswith(mes)

    def __str__(self):
        return f"{self.data}  {self.categoria:<10} R$ {self.valor:>10.2f}  {self.descricao}"

    def para_dict(self):
        return {"data": self.data, "categoria": self.categoria,
                "valor": self.valor, "descricao": self.descricao}


def de_dict(dados):
    return Gasto(dados["data"], dados["categoria"],
                 float(dados["valor"]), dados["descricao"])
