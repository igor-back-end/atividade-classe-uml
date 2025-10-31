from bancolista import BancoLista
from contacorrente import ContaCorrente

def menu_operacoes(banco_selecionado: BancoLista):
    
    while True:
        print(f"\n=== Operações no [{banco_selecionado.nome}] ===")
        opcao = input("""
1. Cadastrar uma conta
2. Procurar uma conta
3. Debitar (Sacar)
4. Creditar (Depositar)
5. Transferir (dentro do banco)
6. Consultar saldo
7. Voltar ao menu principal

\n-> Digite o número da ação que deseja realizar: """)

        if opcao == "1":
            titular = input("\n-> Digite o nome do titular da conta: ")
            cpf = input("\n-> Digite o CPF do titular da conta: ")
            
            banco_selecionado.cadastrar(ContaCorrente(titular, cpf))

        elif opcao == "2":
            numero = int(input("\n-> Digite o número da conta: "))
            conta = banco_selecionado.procurar_conta(numero)

            if conta:
                print(conta) 
            else:
                print("Conta inexistente!")

        elif opcao == "3":
            numero = int(input("\n-> Digite o numero da conta: "))
            valor = float(input("\n-> Digite o valor que deseja retirar: "))
            banco_selecionado.debitar(numero, valor)

        elif opcao == "4":
            numero = int(input("\n-> Digite o numero da conta: "))
            valor = float(input("\n-> Digite o valor que deseja adicionar: "))
            banco_selecionado.creditar(numero, valor)

        elif opcao == "5":
            numeroRemetente = int(input("\n-> Digite o número da conta de origem: "))
            numeroDestinatario = int(input("\n-> Digite o número da conta de destino: "))
            valor = float(input("\n-> Digite o valor que deseja transferir: "))
            banco_selecionado.transferir(numeroRemetente, numeroDestinatario, valor)

        elif opcao == "6":
            numero = int(input("\n-> Digite o número da conta: "))
            banco_selecionado.consultar_saldo(numero)

        elif opcao == "7":
            print("Retornando ao menu principal...")

            break
        else:
            print("\nDigite uma opção válida!")


def main():
    """Função principal que gerencia a lista de bancos."""
    
    lista_de_bancos = [
        BancoLista("Banco Digital"),
        BancoLista("Banco Tradicional")
    ]

    while True:
        print("\n=== Sistema Bancário Central ===")
        print("Por favor, selecione um banco para operar:")
        
        for i, banco in enumerate(lista_de_bancos):
            print(f"{i + 1}. {banco.nome}") 
        
        print("\nOpções adicionais:")
        print(f"{len(lista_de_bancos) + 1}. Criar novo banco")
        print("0. Sair do Sistema")

        opcao_banco = input("\n-> Digite sua escolha: ")

        if opcao_banco == "0":
            print("Saindo do sistema...")
            break
    
        elif opcao_banco == str(len(lista_de_bancos) + 1):
            nome_novo_banco = input("-> Digite o nome do novo banco: ")
            if nome_novo_banco:
                novo_banco = BancoLista(nome_novo_banco)
                lista_de_bancos.append(novo_banco)
                print(f"Banco '{nome_novo_banco}' criado com sucesso!")
            else:
                print("Nome inválido.")
            continue 

        else:
            try:

                indice_banco = int(opcao_banco) - 1
                
                if 0 <= indice_banco < len(lista_de_bancos):
                    banco_escolhido = lista_de_bancos[indice_banco]
                    
                    menu_operacoes(banco_escolhido)
                else:
                    print("Opção inválida. Tente novamente.")
            except ValueError:
                print("Entrada inválida. Por favor, digite um número.")


if __name__ == "__main__":
    main()