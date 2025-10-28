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

class ContaCorrente(Conta):
    def __init__(self, titular, cpf):
        super().__init__(titular, cpf, "corrente")


class Banco:
    def __init__(self):
        self.contas = [] 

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
    
def main():
    banco = Banco()

    while True:
        print("\n=== Bem-vindo ao banco ===")
        opcao = input("""
1. Cadastrar uma conta
2. Procurar uma conta
3. Debitar (Sacar)
4. Creditar (Depositar)
5. Transferir
6. Consultar saldo
7. Sair

\n-> Digite o número da ação que deseja realizar: """)

        if opcao == "1":
            titular = input("\n-> Digite o nome do titular da conta: ")
            cpf = input("\n-> Digite o CPF do titular da conta: ")
            banco.cadastrar(ContaCorrente(titular, cpf))

        elif opcao == "2":
            numero = int(input("\n-> Digite o número da conta: "))
            conta = banco.procurar_conta(numero)

            if conta:
                print(conta) 
            else:
                print("Conta inexistente!")

        elif opcao == "3":
            numero = int(input("\n-> Digite o numero da conta: "))
            valor = float(input("\n-> Digite o valor que deseja retirar: "))
            banco.debitar(numero, valor)

        elif opcao == "4":
            numero = int(input("\n-> Digite o numero da conta: "))
            valor = float(input("\n-> Digite o valor que deseja adicionar: "))
            banco.creditar(numero, valor)

        elif opcao == "5":
            numeroRemetente = int(input("\n-> Digite o número da conta de origem: "))
            numeroDestinatario = int(input("\n-> Digite o número da conta de destino: "))
            valor = float(input("\n-> Digite o valor que deseja transferir: "))
            banco.transferir(numeroRemetente, numeroDestinatario, valor)

        elif opcao == "6":
            numero = int(input("\n-> Digite o número da conta: "))
            banco.consultar_saldo(numero)

        elif opcao == "7":
            print("Saindo...")
            break
        else:
            print("\nDigite uma opção válida!")

main()