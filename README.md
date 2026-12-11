
# StockFlow 

O **StockFlow** é um projeto desenvolvido em Python com o objetivo de simular um sistema de gerenciamento de estoque e vendas. A aplicação permite administrar produtos, cadastrar clientes e realizar compras por meio de um carrinho.

O projeto foi desenvolvido com foco na prática de programação, organização de código e modularização, utilizando diferentes arquivos Python para separar as responsabilidades do sistema.

## Funcionalidades

- **Gerenciamento de clientes:** cadastro e consulta de clientes.
- **Controle de estoque:** gerenciamento e consulta dos produtos disponíveis.
- **Carrinho de compras:** permite adicionar e remover produtos durante a compra.
- **Sistema de vendas:** simula o processo de compra realizado pelo cliente.
- **Validação de dados:** validação de entradas para evitar informações inválidas durante a execução.

## Estrutura do projeto

O projeto está dividido em quatro arquivos principais:

| Arquivo | Responsabilidade |
|---|---|
| `cliente.py` | Gerenciamento das informações dos clientes. |
| `estoque.py` | Controle e gerenciamento dos produtos em estoque. |
| `carrinho.py` | Gerenciamento dos produtos adicionados ao carrinho. |
| `index.py` | Arquivo principal responsável por iniciar e integrar as funcionalidades do sistema. |

## Tecnologias utilizadas

- Python 3
- Programação modular
- Estruturas condicionais e de repetição
- Funções
- Importação de módulos
  
## Como executar

Para executar o StockFlow localmente, siga os passos abaixo:

**1. Clone o repositório**

```bash
git clone URL_DO_REPOSITORIO
```

**2. Acesse a pasta do projeto**

```bash
cd stockflow
```

**3. Execute o arquivo principal**

```bash
python index.py
```

Certifique-se de ter o Python 3 instalado em sua máquina.

## Como utilizar

Após executar o arquivo `index.py`, o sistema apresentará as opções disponíveis no menu principal.

A utilização segue o seguinte fluxo:

1. **Gerenciar clientes:** acesse as funcionalidades de cadastro e consulta de clientes.
2. **Gerenciar estoque:** consulte os produtos disponíveis e utilize as opções de gerenciamento.
3. **Acessar o carrinho:** adicione ou remova produtos para organizar uma compra.
4. **Finalizar a compra:** realize o processo de compra utilizando os produtos adicionados ao carrinho.

**Observação:** a movimentação de saída dos produtos no estoque ainda precisa ser realizada manualmente após uma compra.

## Possíveis melhorias

O StockFlow ainda possui funcionalidades que podem ser aprimoradas em futuras versões:

- **Automatização da movimentação de estoque:** implementar a entrada e saída automática de produtos. Atualmente, quando um cliente realiza uma compra, a baixa dos produtos no estoque precisa ser feita manualmente.
- **Cálculo do valor total da compra:** adicionar o cálculo e a exibição do preço total dos produtos ao finalizar uma compra, funcionalidade que ainda não está implementada.
- **Produtos pré-cadastrados:** implementar uma lista de produtos iniciais no sistema, permitindo que o usuário acesse a área do cliente e realize compras sem precisar cadastrar os produtos manualmente a cada execução.

## Objetivo

Este projeto faz parte do meu processo de aprendizado em Engenharia de Software, sendo desenvolvido para colocar em prática conceitos de Python, lógica de programação e organização de projetos.
