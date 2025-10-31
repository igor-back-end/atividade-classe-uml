from conta import Conta

class BancoLista:
    def __init__(self, nome):
        self.nome = nome
        self.contas = []
        
    def __str__(self):
        return self.nome

    def cadastrar(self, conta: Conta):
        self.contas.append(conta)
        print(f"\nConta {conta.get_numero()} cadastrada para {conta._titular}.")

    def procurar_conta(self, numero):
        for conta in self.contas:
            if conta.get_numero() == numero:
                return conta
        return None
    
    def debitar(self, numero, valor):
        conta = self.procurar_conta(numero)

        if conta:
            conta.debitar(valor)
        else:
            print("Conta Inexistente!")
    
    def creditar(self, numero, valor):
        conta = self.procurar_conta(numero)

        if conta:
            conta.creditar(valor)
        else:
            print("Conta Inexistente!")

    def transferir(self, origem, destino, valor):
        contaRemetente = self.procurar_conta(origem)
        if not contaRemetente:
            print("A conta de origem não existe!")
            return 
            
        contaDestinatario = self.procurar_conta(destino)
        if not contaDestinatario:
            print("A conta de destino não existe!")
            return
        
        sucesso_debito = contaRemetente.debitar(valor)
        if sucesso_debito:
            contaDestinatario.creditar(valor)
            print("Transferência concluída.")
    
    def consultar_saldo(self, numero):
        conta = self.procurar_conta(numero)

        if conta:
            print(f"O saldo da conta {numero} é: R$ {conta.get_saldo():.2f}")
        else:
            print("Conta inexistente!")