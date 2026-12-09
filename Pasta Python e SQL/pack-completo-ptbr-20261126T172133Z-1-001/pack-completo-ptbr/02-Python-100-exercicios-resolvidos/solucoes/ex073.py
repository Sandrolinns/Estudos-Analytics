consultas = ["08:00 Gomes", "08:20 Pereira", "08:40 Lima", "09:00 Dias"]

while True:
    try:
        numero = int(input("Que consulta você quer ver? (1-4) "))
        if numero < 1:
            raise IndexError
        detalhe = consultas[numero - 1]
    except ValueError:
        print("Tem que ser um número inteiro.")
    except IndexError:
        print(f"Não existe a consulta número {numero}.")
    else:
        print(f"Consulta {numero}: {detalhe}")
        break
