class Aluno:
    def __init__(self, nome):
        self.nome = nome
        self.notas = []

    def adicionar_nota(self, nota):
        self.notas.append(nota)

    def media(self):
        if not self.notas:
            return 0
        return sum(self.notas) / len(self.notas)

    def situacao(self):
        if self.media() >= 7 and min(self.notas) >= 6:
            return "Aprovado"
        if self.media() >= 4:
            return "Exame"
        return "Reprovado"

    def __str__(self):
        return f"{self.nome:<10} notas {self.notas}  média {self.media():.1f}  {self.situacao()}"

planilha = {"Lúcia": [8, 7, 9], "Tomás": [9, 4, 7], "Bruna": [2, 5, 3]}
turma = []
for nome, notas in planilha.items():
    aluno = Aluno(nome)
    for nota in notas:
        aluno.adicionar_nota(nota)
    turma.append(aluno)

for aluno in turma:
    print(aluno)
aprovados = [a.nome for a in turma if a.situacao() == "Aprovado"]
print("Aprovados direto:", ", ".join(aprovados))
