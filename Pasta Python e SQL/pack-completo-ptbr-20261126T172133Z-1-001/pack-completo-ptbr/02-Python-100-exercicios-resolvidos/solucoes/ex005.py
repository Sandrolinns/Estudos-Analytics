registro = input("Como aparece no cadastro: ")

sobrenome, nomes = registro.split(", ")
sobrenome = sobrenome.strip().title()
nomes = nomes.strip().title()
primeiro_nome = nomes.split(" ")[0]

print(f"Carteirinha: {nomes} {sobrenome}")
print(f"Saudação: Olá, {primeiro_nome}!")
print(f"Tamanho do nome completo: {len(nomes + ' ' + sobrenome)} caracteres")
