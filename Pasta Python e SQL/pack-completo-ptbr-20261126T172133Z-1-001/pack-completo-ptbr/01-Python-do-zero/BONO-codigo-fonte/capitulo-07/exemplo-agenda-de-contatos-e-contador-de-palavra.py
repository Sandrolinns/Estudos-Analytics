# Capítulo 7 — Exemplo: Agenda de contatos e contador de palavras

# Agenda de contatos
agenda = {}

while True:
    print("\n1) Adicionar  2) Buscar  3) Listar  4) Sair")
    opcao = input("Opção: ")

    if opcao == "1":
        nome = input("Nome: ").strip().title()
        telefone = input("Telefone: ").strip()
        if nome in agenda:
            print(f"{nome} já existia, o telefone foi atualizado.")
        agenda[nome] = telefone
    elif opcao == "2":
        nome = input("Quem você procura? ").strip().title()
        telefone = agenda.get(nome)
        if telefone is None:
            print("Não está na agenda.")
        else:
            print(f"{nome}: {telefone}")
    elif opcao == "3":
        for nome in sorted(agenda):
            print(f"{nome:<12} {agenda[nome]}")
    elif opcao == "4":
        break

texto = """O ônibus passa a cada dez minutos. Se um ônibus vem lotado,
espero o próximo ônibus e chego igual."""

contagem = {}
for palavra in texto.lower().split():
    palavra = palavra.strip(".,")           # tira a pontuação grudada
    contagem[palavra] = contagem.get(palavra, 0) + 1

mais_repetida = ""
maximo = 0
for palavra, vezes in contagem.items():
    if vezes > maximo:
        mais_repetida = palavra
        maximo = vezes

print(f"Palavras no total: {sum(contagem.values())}")
print(f"Palavras diferentes: {len(contagem)}")
print(f"A mais repetida: '{mais_repetida}' ({maximo} vezes)")
