opção = 0
while opção != 4:
    print("\n----- menu -----")
    print("1. Adicionar um pedido")
    print("2. Cancelar o pedido")
    print("3. Ver total do pedido")
    print("4. Sair")
    opção = int(input("Escolha uma opção: "))
    if opção == 1:
        valor = float(input("Digite o valor do item: "))
    elif opção == 2:
        valor = float(input("Digite o valor do item a ser cancelado: "))
    elif opção == 3:
        pass
    elif opção == 4:
        print("Encerrando o programa...")
    else:
        print("Opção inválida! Tente novamente.")
print("Obrigado por usar o sistema da Lanchonete!")
