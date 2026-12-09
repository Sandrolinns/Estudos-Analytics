def cpf_valido(texto):
    """True se tiver 11 dígitos, descontando pontos e traço."""
    limpo = texto.replace(".", "").replace("-", "").strip()
    return limpo.isdigit() and len(limpo) == 11


def nome_valido(texto):
    """True se tiver pelo menos nome e sobrenome, só com letras."""
    partes = texto.split()
    if len(partes) < 2:
        return False
    for parte in partes:
        if not parte.isalpha():
            return False
    return True


def categoria(idade):
    """Categoria da corrida conforme a idade."""
    if idade < 18:
        return "juvenil"
    if idade < 40:
        return "geral"
    return "master"

inscritos = [("Lúcia Fernandes", "529.982.247-25", 29), ("Pedro", "75749118606", 45),
             ("Ana M4ria Souza", "26647378219", 17), ("Omar Dias", "123", 52),
             ("Sofia Paz", "88300596178", 16)]

aceitos = 0
for nome, cpf, idade in inscritos:
    if not nome_valido(nome):
        print(f"Recusado: {nome!r} não é um nome completo válido")
    elif not cpf_valido(cpf):
        print(f"Recusado: CPF {cpf!r} inválido para {nome}")
    else:
        aceitos = aceitos + 1
        print(f"Aceito: {nome} ({idade} anos, categoria {categoria(idade)})")
print(f"{aceitos} de {len(inscritos)} inscritos aceitos.")
