# Capítulo 5 — Exemplo: Padronizar um nome e montar um e-mail

# Padronizar um nome digitado à mão e montar o e-mail
bruto = input("Nome e sobrenome: ")

limpo = bruto.strip()             # tira espaços das pontas
nome_completo = limpo.title()     # Primeira Maiúscula Em Cada Palavra

partes = limpo.lower().split()    # ["maria", "conceição"]
nome = partes[0]
sobrenome = partes[-1]

# o e-mail não pode ter acentos nem ç
sobrenome_ascii = sobrenome.replace("ç", "c").replace("ã", "a").replace("õ", "o")
sobrenome_ascii = sobrenome_ascii.replace("á", "a").replace("é", "e").replace("í", "i")
sobrenome_ascii = sobrenome_ascii.replace("ó", "o").replace("ú", "u").replace("ê", "e")

email = nome[0] + sobrenome_ascii + "@clube.com.br"

print(f"Nome: {nome_completo}")
print(f"E-mail: {email}")
print(f"Iniciais: {nome[0].upper()}{sobrenome[0].upper()}")
