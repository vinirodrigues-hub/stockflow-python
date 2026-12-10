import cliente
import estoque
import time

def menu():

    print("Bem vindo a nossa loja!")
    print("1 - Area do cliente")
    print("2 - Area do estoque")
    print("0 - Sair")

def main():
    while True:
        menu()
        opcao = input("Como deseja prosseguir? ")
        if opcao == "1":
            cliente.main()
        elif opcao == "2":
            estoque.main()
        elif opcao == "0":
            print("Saindo...")
            time.sleep(1.5)
            print("Você saiu do sistema!")
            break
        else:
            print("Opção inválida!")
main()