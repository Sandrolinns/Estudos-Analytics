SENHA_CORRETA = "4821"
MAX_TENTATIVAS = 3

tentativas = 0
acesso = False

while tentativas < MAX_TENTATIVAS:
    senha = input("Digite sua senha: ")
    tentativas = tentativas + 1
    if senha == SENHA_CORRETA:
        acesso = True
        break
    restantes = MAX_TENTATIVAS - tentativas
    print(f"Senha incorreta. Tentativas restantes: {restantes}.")

if acesso:
    print(f"Bem-vindo. Você entrou na tentativa {tentativas}.")
else:
    print("Cartão retido. Procure sua agência.")
