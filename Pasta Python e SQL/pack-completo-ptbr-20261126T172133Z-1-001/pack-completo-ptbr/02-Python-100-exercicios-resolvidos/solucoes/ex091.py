inscritos = ["Marcela Ribeiro", "Tomás Guimarães", "Lúcia Paz", "Ariel Souza"]

with open("lista_de_espera.txt", "w", encoding="utf-8") as arquivo:
    for nome in inscritos:
        arquivo.write(nome + "\n")

print("Lista de espera da oficina de cerâmica:")
with open("lista_de_espera.txt", encoding="utf-8") as arquivo:
    posicao = 0
    for linha in arquivo:
        posicao = posicao + 1
        print(f"{posicao}. {linha.strip()}")
print(f"Há {posicao} pessoas esperando vaga.")
