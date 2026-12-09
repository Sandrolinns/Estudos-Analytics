def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

class SaldoInsuficiente(Exception):
    pass

contas = {
    "12345678000195": {"titular": "Hortifrúti Seu Zé", "saldo": 600.0},
    "52998224725": {"titular": "Ana Gomes", "saldo": 168.0},
    "11222333000181": {"titular": "Clube Bairro Norte", "saldo": 32.0},
}

def transferir(origem, destino, valor):
    for chave in (origem, destino):
        if not chave.isdigit() or len(chave) not in (11, 14):
            raise ValueError(f"chave Pix mal formada: {chave}")
    if valor <= 0:
        raise ValueError(f"valor inválido: {reais(valor)}")
    conta_origem = contas[origem]      # KeyError se não existir
    conta_destino = contas[destino]
    if conta_origem["saldo"] < valor:
        raise SaldoInsuficiente(f"{conta_origem['titular']} só tem "
                                f"{reais(conta_origem['saldo'])}")
    conta_origem["saldo"] -= valor
    conta_destino["saldo"] += valor

lote = [
    ("12345678000195", "52998224725", 120),
    ("52998224725", "11222333000181", 360),
    ("12345678000195", "99999999999", 4),
    ("1234567800019", "52998224725", 2),
    ("11222333000181", "12345678000195", -1),
    ("11222333000181", "52998224725", 32),
]

aplicadas = 0
recusadas = 0
for numero, (origem, destino, valor) in enumerate(lote, start=1):
    try:
        transferir(origem, destino, valor)
        aplicadas += 1
        print(f"#{numero} OK: {reais(valor)} de ...{origem[-4:]} para ...{destino[-4:]}")
    except KeyError as erro:
        recusadas += 1
        print(f"#{numero} recusada: a chave {erro} não existe")
    except (ValueError, SaldoInsuficiente) as erro:
        recusadas += 1
        print(f"#{numero} recusada: {erro}")

print(f"\nAplicadas: {aplicadas}, recusadas: {recusadas}")
for dados in contas.values():
    print(f"  {dados['titular']:<22}{reais(dados['saldo']):>14}")
