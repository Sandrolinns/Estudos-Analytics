# Capítulo 3 — Exemplo: Classificar a nota de uma prova

# nota.py — reprovado, exame ou aprovado?
nota = int(input("Nota da prova (0 a 10): "))

if nota < 0 or nota > 10:
    print("Essa nota não existe. Tem que ser de 0 a 10.")
elif nota >= 7:
    print("Aprovado direto. Não precisa fazer exame.")
elif nota >= 4:
    print("Ficou de exame. Você precisa fazer o exame final.")
else:
    print("Reprovado na disciplina.")
