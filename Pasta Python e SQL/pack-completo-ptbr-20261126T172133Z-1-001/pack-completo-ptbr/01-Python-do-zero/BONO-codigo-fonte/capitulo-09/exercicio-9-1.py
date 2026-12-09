# Capítulo 9 — Solução do exercício 9.1

def pedir_numero(mensagem):
    """Insiste até o usuário digitar um número válido."""
    while True:
        texto = input(mensagem)
        try:
            return float(texto)      # se converter, sai da função
        except ValueError:
            print(f"«{texto}» não é um número. Tente de novo.")


a = pedir_numero("Primeiro número: ")
b = pedir_numero("Segundo número: ")
operacao = input("Operação (+, -, *, /): ")

if operacao == "+":
    print(f"Resultado: {a + b}")
elif operacao == "-":
    print(f"Resultado: {a - b}")
elif operacao == "*":
    print(f"Resultado: {a * b}")
elif operacao == "/":
    try:
        print(f"Resultado: {a / b}")
    except ZeroDivisionError:      # só a divisão pode falhar aqui
        print("Não dá para dividir por zero.")
else:
    print(f"Não conheço a operação «{operacao}».")
