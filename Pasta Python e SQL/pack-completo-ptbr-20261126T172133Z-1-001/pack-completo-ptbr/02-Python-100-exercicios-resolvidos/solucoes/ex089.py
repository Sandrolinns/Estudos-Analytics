class Sobreposicao(Exception):
    pass

def para_minutos(hora):
    horas, minutos = hora.split(":")
    return int(horas) * 60 + int(minutos)

def para_hora(minutos):
    return f"{minutos // 60:02d}:{minutos % 60:02d}"

class Horario:
    def __init__(self, cliente, servico, inicio, duracao):
        self.cliente = cliente
        self.servico = servico
        self.inicio = para_minutos(inicio)
        self.fim = self.inicio + duracao

    def se_sobrepoe(self, outro):
        return self.inicio < outro.fim and outro.inicio < self.fim

    def __str__(self):
        return f"{para_hora(self.inicio)}-{para_hora(self.fim)}  {self.cliente:<8}{self.servico}"

class Agenda:
    def __init__(self, abre="09:00", fecha="13:00"):
        self.abre = para_minutos(abre)
        self.fecha = para_minutos(fecha)
        self.horarios = []

    def agendar(self, horario):
        if horario.inicio < self.abre or horario.fim > self.fecha:
            raise ValueError(f"{horario.cliente}: fora do horário de atendimento")
        for outro in self.horarios:
            if horario.se_sobrepoe(outro):
                raise Sobreposicao(f"{horario.cliente}: coincide com {outro.cliente} "
                                   f"({para_hora(outro.inicio)}-{para_hora(outro.fim)})")
        self.horarios.append(horario)

    def listar(self):
        for horario in sorted(self.horarios, key=lambda h: h.inicio):
            print(f"  {horario}")

agenda = Agenda()
pedidos = [Horario("Carla", "corte", "09:00", 30), Horario("Mauro", "luzes", "10:00", 90),
           Horario("Vera", "corte", "09:20", 30), Horario("Lari", "escova", "09:30", 30),
           Horario("Pedro", "corte", "12:45", 30), Horario("Sofi", "corte", "11:30", 30)]
for horario in pedidos:
    try:
        agenda.agendar(horario)
        print(f"Agendado {horario.cliente} às {para_hora(horario.inicio)}")
    except (Sobreposicao, ValueError) as erro:
        print(f"Recusado {erro}")
print("Agenda do dia:")
agenda.listar()
