import cliente

carrinho = []

def menu():
    print("========== CARRINHO ===========")
    for produtos_carrinho in carrinho:
        print(f"Nome: {produtos_carrinho['nome']}")
        print(f"Preço: {produtos_carrinho['preço']}")
        print(f"Quantidade: {produtos_carrinho['quantidade']}")
    print("1 - Finalizar compra")
    print("0 - Voltar as compras")

def main():
    while True:
        menu()
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            cliente.finalizar_compra()
        elif opcao == "0":
            break

main()