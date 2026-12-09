# Capítulo 12 — Solução do exercício 12.1

class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self._saldo = saldo_inicial     # o sublinhado avisa: não mexer de fora

    def depositar(self, valor):
        if valor <= 0:
            print("O depósito tem que ser maior que zero.")
            return False
        self._saldo += valor
        return True

    def sacar(self, valor):
        if valor <= 0:
            print("O saque tem que ser maior que zero.")
            return False
        if valor > self._saldo:
            print(f"Saldo insuficiente: você tem R$ {self._saldo:,.2f}.")
            return False
        self._saldo -= valor
        return True

    def saldo(self):
        return self._saldo

    def __str__(self):
        return f"Conta de {self.titular}: R$ {self._saldo:,.2f}"

conta = ContaBancaria("Ana", 1000)
conta.depositar(2500)
conta.sacar(5000)
conta.sacar(-100)
conta.sacar(800)
print(conta)
