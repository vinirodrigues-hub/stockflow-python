import time

def menu():
    print("========== ESTOQUE ==========")
    print("1 - Cadastrar produto")
    print("2 - Remover produto")
    print("3 - Registrar entrada")
    print("4 - Registrar saída")
    print("5 - Listar produtos")
    print("6 - Buscar produto")
    print("0 - Sair")

def solicitar_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro.")

def solicitar_float(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Entrada inválida. Por favor, digite um número válido e com ponto decimal.")

def solicitar_quantidade(mensagem):
    while True:
        quantidade = solicitar_inteiro(mensagem)

        if quantidade <= 0:
            print("Digite uma quantidade maior que zero!")
            continue

        return quantidade
    
produtos = []
def cadastro_produto():
    print("O que deseja cadastrar?")
    nome = input("Nome do produto: ").strip().lower()
    cod_produto = solicitar_inteiro("Código do produto: ")
    preco = solicitar_float("Preço do produto: ")
    quantidade = solicitar_quantidade("Quantidade do produto:")
    for produto in produtos:
        if produto['cod_produto'] == cod_produto:
            print("Produto já cadastrado!")
            return
    print("Cadastrando produto...")
    time.sleep(1.5)
    print("Produto cadastrado com sucesso!")
    produto = {
        "nome": nome,
        "cod_produto": cod_produto,
        "preco": preco,
        "quantidade": quantidade
    }
    produtos.append(produto)

def remocao_produto():
    if len(produtos) == 0:
        print("Não há produtos cadastrados")
    else:
        print("Produtos cadastrados: ")
        for produto in produtos:
            print(f"Nome: {produto['nome']}")
            print(f"Código: {produto['cod_produto']}")
            print(f"Preço: {produto['preco']}")
            print(f"Quantidade: {produto['quantidade']}")
        cod_remover = int(input("Digite o código do produto que deseja remover: "))
        for produto in produtos:
            if produto['cod_produto'] == cod_remover:
                produtos.remove(produto)
                print("Aguarde a remoção...")
                time.sleep(1.5)
                print("Produto removido com sucessso!")
                break

def registro_entrada():
    if len(produtos) == 0:
            print("Não há produtos cadastrados")
    else:
        for produto in produtos:
            quantidade_entrada = solicitar_quantidade(f"Digite quantos produtos entraram no estoque do produto {produto['nome']}: ")
            produto['quantidade'] += quantidade_entrada      

def registro_saida():
     if len(produtos) == 0:
                print("Não há produtos cadastrados")
     else:
        for produto in produtos:
            quantidade_entrada = solicitar_quantidade(f"Digite quantos produtos sairam do estoque do produto {produto['nome']}: ")
            produto['quantidade'] -= quantidade_entrada

def lista_produtos():
    if len(produtos) == 0:
        print("Não há produtos cadastrados")
    else:
        print("Produtos cadastrados:")
        for produto in produtos:
            print(f"Nome: {produto['nome']}")
            print(f"Código: {produto['cod_produto']}")
            print(f"Preço: {produto['preco']}")
            print(f"Quantidade: {produto['quantidade']}")

def busca_produto():
    if len(produtos) == 0:
        print("Não há produtos cadastrados")
    else:
        nome_busca = input("Digite o nome do produto que deseja buscar: ").strip().lower()
        for produto in produtos:
            if produto['nome'] == nome_busca:
                print("Buscando produto...")
                time.sleep(1.5)
                print("Produto encontrado: ")
                print(f"Nome: {produto['nome']}")
                print(f"Código: {produto['cod_produto']}")
                print(f"Preço: {produto['preco']}")
                print(f"Quantidade: {produto['quantidade']}")            

def main():
   while True:
       menu()
       opcao = input("Escolha uma opção: ")
       if opcao == "1":
           cadastro_produto()
       elif opcao == "2":
           remocao_produto()
       elif opcao == "3":
           registro_entrada()
       elif opcao == "4":
           registro_saida()
       elif opcao == "5":
           lista_produtos()
       elif opcao == "6":
           busca_produto()
       elif opcao == "0":
           print("Saindo...")
           time.sleep(1.5)
           break
       else:
           print("Opção inválida!")

