Simulador de Sistema Bancário

Este é um projeto simples em Python que simula as operações básicas de um sistema bancário. Ele utiliza conceitos de Programação Orientada a Objetos (POO), incluindo classes, herança e classes abstratas, para gerenciar contas bancárias.

Funcionalidades

O sistema permite ao usuário realizar as seguintes operações através de um menu interativo no terminal:

1. Cadastrar uma conta: Cria uma nova conta corrente para um titular com um CPF. O número da conta é gerado automaticamente.

2. Procurar uma conta: Busca e exibe os detalhes de uma conta existente pelo seu número.

3. Debitar (Sacar): Retira um valor do saldo de uma conta, com verificação de saldo insuficiente.

4. Creditar (Depositar): Adiciona um valor ao saldo de uma conta.

5. Transferir: Move um valor de uma conta de origem para uma conta de destino, com verificação de existência das contas e saldo.

6. Consultar saldo: Exibe o saldo atual de uma conta específica.

7. Sair: Encerra a aplicação.

Estrutura do Projeto

O código é estruturado em torno de três classes principais e uma função de execução:

Conta(ABC)
-Uma classe abstrata que serve como modelo base para todos os tipos de conta.
-Atributos: _titular, _cpf, _numero, _tipoDeConta, _saldo.
-Métodos: creditar(valor), debitar(valor), get_saldo(), get_numero().
-Utiliza um contador de classe (_contador_numero) para garantir que cada conta tenha um número único.

ContaCorrente(Conta)
-Uma classe filha que herda de Conta.
-Representa uma conta do tipo "corrente".

Banco
-A classe principal que gerencia todas as contas e orquestra as operações.
-Atributos: contas (uma lista que armazena todas as instâncias de Conta).
-Métodos: cadastrar(conta), procurar_conta(numero), debitar(numero, valor), creditar(numero, valor), transferir(origem, destino, valor), consultar_saldo(numero).

main()
-A função que executa o loop principal do programa, exibindo o menu de opções e capturando a entrada do usuário para interagir com a classe Banco.

Como Executar

Pré-requisitos
-Ter o Python 3 instalado em seu sistema.

Passos
1. Salve o código em um arquivo com a extensão .py (por exemplo, banco.py).
2. Abra um terminal ou prompt de comando.
3. Navegue até o diretório onde você salvou o arquivo.
4. Execute o script com o seguinte comando: python banco.py
5. Siga as instruções apresentadas no menu do terminal.