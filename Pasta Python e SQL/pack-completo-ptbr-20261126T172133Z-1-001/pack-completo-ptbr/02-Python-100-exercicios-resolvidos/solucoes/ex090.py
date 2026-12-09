def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

class Consulta:
    def __init__(self, data, motivo, valor):
        self.data = data            # texto "AAAA-MM-DD"
        self.motivo = motivo
        self.valor = valor

class Mascote:
    def __init__(self, nome, especie, dono):
        self.nome = nome
        self.especie = especie
        self.dono = dono
        self.consultas = []

    def total_faturado(self):
        return sum(c.valor for c in self.consultas)

    def ultima_consulta(self):
        if not self.consultas:
            return None
        return max(c.data for c in self.consultas)

    def __str__(self):
        return f"{self.nome} ({self.especie}, de {self.dono})"

class Veterinaria:
    def __init__(self):
        self.mascotes = {}

    def cadastrar(self, mascote):
        self.mascotes[mascote.nome.lower()] = mascote

    def atender(self, nome, data, motivo, valor):
        if nome.lower() not in self.mascotes:
            raise KeyError(nome)
        self.mascotes[nome.lower()].consultas.append(Consulta(data, motivo, valor))

    def ranking(self):
        return sorted(self.mascotes.values(), key=lambda m: m.total_faturado(), reverse=True)

    def sem_consultas_desde(self, data):
        return [m for m in self.mascotes.values()
                if m.ultima_consulta() is None or m.ultima_consulta() < data]

clinica = Veterinaria()
for dados in [("Thor", "cachorro", "Fam. Pires"), ("Mimi", "gata", "Lu Dias"), ("Bob", "cachorro", "N. Gomes")]:
    clinica.cadastrar(Mascote(*dados))
atendimentos = [("Thor", "2026-03-10", "vacina", 72), ("mimi", "2026-05-02", "consulta de rotina", 60),
                ("Thor", "2026-08-21", "ferimento", 168), ("Totó", "2026-09-01", "consulta de rotina", 60),
                ("Mimi", "2026-09-15", "castração", 380)]
for nome, data, motivo, valor in atendimentos:
    try:
        clinica.atender(nome, data, motivo, valor)
    except KeyError as erro:
        print(f"Não está cadastrado o mascote {erro}")

print("Faturamento por mascote:")
for mascote in clinica.ranking():
    print(f"  {str(mascote):<32}{len(mascote.consultas)} consulta(s){reais(mascote.total_faturado()):>14}")
print("Para lembrete (sem consultas desde 2026-09-01):")
for mascote in clinica.sem_consultas_desde("2026-09-01"):
    print(f"  {mascote.nome}, última: {mascote.ultima_consulta() or 'nunca'}")
