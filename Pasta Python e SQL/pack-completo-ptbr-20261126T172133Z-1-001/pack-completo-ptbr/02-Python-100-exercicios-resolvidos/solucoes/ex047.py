notas = [("Ana Clara", 8), ("Bruno", 3), ("Camila", 7), ("Davi", 4),
         ("Emília", 10), ("Felipe", 2), ("Giovana", 6), ("Heitor", 7)]

aprovados = [nome for nome, nota in notas if nota >= 7]
exame_final = [nome for nome, nota in notas if 4 <= nota < 7]
reprovados = [nome for nome, nota in notas if nota < 4]
so_notas = [nota for _, nota in notas]

print("Aprovados direto (7 ou mais):", aprovados)
print("Exame final (4 a 6):", exame_final)
print("Reprovados (menos de 4):", reprovados)
print(f"Média da turma: {sum(so_notas) / len(so_notas):.2f}")
print(f"Não reprovaram: {len(aprovados) + len(exame_final)} de {len(notas)}")
print("Notas com um ponto extra por frequência:", [min(nota + 1, 10) for nota in so_notas])
