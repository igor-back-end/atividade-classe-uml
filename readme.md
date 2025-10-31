# Sistema Bancário Simples em Python

Este é um projeto de simulação de um sistema bancário, desenvolvido em Python com foco em Programação Orientada a Objetos.

A aplicação é executada via terminal (CLI) e permite ao usuário gerenciar múltiplas instituições bancárias (múltiplos bancos), onde cada instituição gerencia seu próprio conjunto de contas de clientes.

## Funcionalidades Principais

O sistema agora suporta dois níveis de gerenciamento:

### 1. Nível de Sistema (Gerenciamento de Bancos)
* **Múltiplos Bancos:** O sistema pode gerenciar uma lista de vários bancos (instâncias da classe `BancoLista`).
* **Criação Dinâmica de Bancos:** Permite criar uma nova instituição bancária em tempo de execução.
* **Seleção de Banco:** O usuário pode escolher em qual banco deseja realizar as operações.

### 2. Nível de Banco (Gerenciamento de Contas)
Uma vez que um banco é selecionado, o usuário pode:
* **Cadastrar Contas:** Criar novas contas (atualmente `ContaCorrente`) para titulares.
* **Operações Financeiras:**
    * **Creditar (Depositar):** Adicionar fundos a uma conta.
    * **Debitar (Sacar):** Retirar fundos de uma conta, com verificação de saldo.
    * **Consultar Saldo:** Verificar o saldo atual de uma conta.
* **Transferência Interna:** Transferir valores entre duas contas *dentro do mesmo banco*.
* **Busca de Contas:** Localizar uma conta pelo seu número de identificação.

## Estrutura do Projeto

O código é modularizado em quatro arquivos principais para melhor organização:

* **`main.py`**
    * É o ponto de entrada da aplicação (o arquivo que você deve executar).
    * Contém a lógica do menu principal para selecionar, criar ou sair de um banco.
    * Gerencia a lista de todas as instâncias de `BancoLista`.
    * Contém a função `menu_operacoes()`, que é o menu secundário para operar dentro de um banco selecionado.

* **`bancolista.py`**
    * Define a classe `BancoLista`.
    * Cada instância desta classe representa uma instituição bancária (ex: "Banco Digital", "Banco Tradicional").
    * Responsável por gerenciar sua própria lista de contas (`self.contas`).
    * Contém os métodos para as operações financeiras (cadastrar, debitar, creditar, etc.).

* **`conta.py`**
    * Define a classe base abstrata `Conta`.
    * Contém os atributos e métodos comuns a todos os tipos de conta (número, titular, saldo, métodos de debitar e creditar).
    * Gerencia o contador global de números de conta (`_contador_numero`).

* **`contacorrente.py`**
    * Define a classe `ContaCorrente`.
    * Herda da classe `Conta`, representando um tipo específico de conta.

## Como Executar

1.  Certifique-se de que você tem o Python 3 instalado.
2.  Coloque todos os quatro arquivos (`main.py`, `bancolista.py`, `conta.py`, `contacorrente.py`) no mesmo diretório.
3.  Abra um terminal ou prompt de comando nesse diretório.
4.  Execute o arquivo `main.py`:

    ```bash
    python main.py
    ```

5.  Siga as instruções apresentadas no terminal para criar e gerenciar seus bancos e contas.

## Próximos Passos (Possíveis Melhorias)

* **Persistência de Dados:** Implementar uma forma de salvar e carregar os bancos e contas (ex: em arquivos JSON ou SQLite) para que os dados não sejam perdidos ao fechar o programa.
* **Transferência Inter-bancária:** Criar uma funcionalidade no `main.py` para permitir transferências entre contas de bancos diferentes.
* **Numeração de Contas por Banco:** Mover a lógica de `_contador_numero` da classe `Conta` para dentro da classe `BancoLista`, para que cada banco tenha sua própria sequência de números de conta (ex: "Conta 1" no Banco A e "Conta 1" no Banco B).
* **Novos Tipos de Conta:** Criar outras classes que herdem de `Conta`, como `ContaPoupanca` (com um método para