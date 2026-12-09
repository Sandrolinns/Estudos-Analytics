nota1 = int(input("Nota da primeira prova: "))
nota2 = int(input("Nota da segunda prova: "))
frequencia = int(input("Frequência (%): "))

media = (nota1 + nota2) / 2

if frequencia < 75:
    situacao = "reprovado por falta"
elif nota1 >= 6 and nota2 >= 6 and media >= 7:
    situacao = "aprovado (sem exame final)"
elif nota1 >= 4 and nota2 >= 4:
    situacao = "exame final"
else:
    situacao = "reprovado"

print(f"Média: {media:.1f}".replace(".", ","))
print(f"Situação: {situacao}")
