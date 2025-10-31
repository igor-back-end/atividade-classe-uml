# Arquivo: conta.py
from abc import ABC

class Conta(ABC):
    _contador_numero = 0

    def __init__(self, titular, cpf, tipoDeConta):
        Conta._contador_numero += 1
        self._titular = titular
        self._numero = Conta._contador_numero
        self._cpf = cpf
        self._tipoDeConta = tipoDeConta
        self._saldo = 0.0

    def __repr__(self):
        return f"[Conta N°: {self._numero} | Titular: {self._titular} | Saldo: R$ {self._saldo:.2f}]"

    def get_numero(self):
        return self._numero

    def get_saldo(self):
        return self._saldo

    def creditar(self, valor):
        if valor <= 0:
            print("Valor de crédito inválido.")
            return
        self._saldo += valor
        print(f"Crédito de R$ {valor:.2f} realizado. Novo saldo: R$ {self._saldo:.2f}")

    def debitar(self, valor):
        if valor <= 0:
            print("Valor de débito inválido.")
            return False

        if self._saldo < valor:
            print(f"Saldo insufiente. Saldo atual: R$ {self._saldo:.2f}")
            return False

        self._saldo -= valor
        print(f"Débito de R$ {valor:.2f} realizado. Novo saldo: R$ {self._saldo:.2f}")
        return True