import time

def menu():
    print("========== ESTOQUE ==========")
    print("1 - Cadastrar produto")
    print("2 - Registrar entrada")
    print("3 - Registrar saída")
    print("4 - Listar produtos")
    print("5 - Buscar produto")
    print("0 - Sair")

produtos = []
def cadastro_produto():
    print("O que deseja cadastrar?")
    nome = input("Nome do produto: ")
    cod_produto = input("Código do produto: ")
    preco = float(input("Preço do produto: "))
    print("Cadastrando produto...")
    time.sleep(1.5)
    print("Produto cadastrado com sucesso!")
    produto = {
        "nome": nome,
        "cod_produto": cod_produto,
        "preco": preco,
    }
    produtos.append(produto)

def registro_entrada():
    pass

def registro_saida():
    pass

def lista_produtos():
    pass

def busca_produto():
    pass

def main():
   cadastro_produto()
main()