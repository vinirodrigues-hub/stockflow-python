import time
import estoque

carrinho = []

def menu():
    print("========== CARRINHO ===========")
    for produtos_carrinho in carrinho:
        print(f"Nome: {produtos_carrinho['nome']}")
        print(f"Preço: {produtos_carrinho['preço']}")
        print(f"Quantidade: {produtos_carrinho['quantidade']}")
    print("1 - Finalizar compra")
    print("0 - Voltar as compras")

def finalizar_compra():
    if len(carrinho.carrinho) == 0:
        print("O carrinho está vazio. Não é possível finalizar a compra.")
    else:
        print("1 - Cartão de crédito")
        print("2 - Cartão de débito")
        print("3 - Pix")
        pagamento = input("Escolha a opção de pagamento: ")
        while True:

            if pagamento == "1":
                cartao_de_credito = estoque.solicitar_inteiro("Digite a senha do seu cartão: ")
                if len(cartao_de_credito) > 6 or len(cartao_de_credito) < 4:
                    print("A senha deve conter entre 4 e 6 dígitos.")
                else:
                    print("Confirmando pagamento...")
                    time.sleep(1.5)
                    print("Pagamento confirmado! Obrigado pela confiança :)")
                    break
            elif pagamento == "2":
                cartao_de_debito = estoque.solicitar_inteiro("Digite a senha do seu cartão: ")
                if len(cartao_de_debito) > 6 or len(cartao_de_debito) < 4:
                    print("A senha deve conter entre 4 e 6 dígitos.")
                else:
                    print("Confirmando pagamento...")
                    time.sleep(1.5)
                    print("Pagamento confirmado! Obrigado pela confiança :)")
                    break
            elif pagamento == "3":
                print("Confirmando pagamento...")
                time.sleep(1.5)
                print("Pagamento confirmado! Obrigado pela confiança :)")
                break
            else:
                print("Opção inválida!")

def main():
    while True:
        menu()
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            finalizar_compra()
        elif opcao == "0":
            break

