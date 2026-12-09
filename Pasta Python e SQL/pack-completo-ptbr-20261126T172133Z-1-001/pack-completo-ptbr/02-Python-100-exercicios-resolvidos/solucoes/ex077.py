linhas = ["Ana Pereira,8", "Luís Gomes,dez", "Marta Ribeiro", "Sofia Dias,11",
          "João Lopes,6.5", "", "Carla Souza,4"]

notas = {}
for numero, linha in enumerate(linhas, start=1):
    try:
        nome, texto_nota = linha.split(",")
        nota = float(texto_nota)
        if not 1 <= nota <= 10:
            raise ValueError(f"a nota {nota:g} está fora de 1-10")
    except ValueError as erro:
        print(f"Linha {numero} ignorada ({linha!r}): {erro}")
        continue
    notas[nome] = nota

media = sum(notas.values()) / len(notas)
print(f"Carregadas {len(notas)} notas de {len(linhas)} linhas. Média: {media:.2f}")
