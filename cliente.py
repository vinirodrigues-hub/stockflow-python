import carrinho
import estoque
import time

def menu():
    print("========== LOJA VIRTUAL ==========")
    print("1 - Visualizar produtos disponíveis")
    print("2 - Pesquisar produto")
    print("3 - Adicionar produto ao carrinho")
    print("4 - Visualizar carrinho")
    print("5 - Finalizar compra")
    print("0 - Sair")

def adicionar_carrinho():
    if len(estoque.produtos) == 0:
        print("Não há produtos cadastrados")
        return
    nome_produto = input("Digite o nome do produto que deseja adicionar ao carrinho: ").strip().lower()
    for produto in estoque.produtos:
        if nome_produto == produto['nome']:
            quantidade = estoque.solicitar_quantidade(
                f"Digite a quantidade do produto {produto['nome']} que deseja adicionar ao carrinho: "
            )
            if quantidade > produto['quantidade']:
                print(f"Quantidade indisponível. O estoque possui apenas {produto['quantidade']} unidades do produto {produto['nome']}.")
                return
            carrinho.carrinho.append({
                "nome": produto['nome'],
                "preco": produto['preco'],
                "quantidade": quantidade,
            })
            print("Produto adicionado ao carrinho!")
            return
    print("Produto não encontrado.")

def visualizar_carrinho():
    if len(carrinho.carrinho) == 0:
        print("O carrinho está vazio.")
    else:
        carrinho.main()
    

def main():
    while True:
        menu()
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            estoque.lista_produtos()
        elif opcao == "2":
            estoque.busca_produto()
        elif opcao == "3":
            adicionar_carrinho()
        elif opcao == "4":
            visualizar_carrinho()
        elif opcao == "5":
            carrinho.finalizar_compra()
        elif opcao == "0":
            print("Saindo...")
            time.sleep(1.5)
            break
        else:
            print("Opção inválida!")

