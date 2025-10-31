from conta import Conta

class ContaCorrente(Conta):
    def __init__(self, titular, cpf):
        super().__init__(titular, cpf, "corrente")