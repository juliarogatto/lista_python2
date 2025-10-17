lista = []

while True:
    print("LISTA DE COMPRAS")
    print("1 - Adicionar item")
    print("2 - Remover item")
    print("3 - Mostrar lista")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        item = input("Digite o item para adicionar: ")
        lista.append(item)
        print(f"{item} adicionado com sucesso!")
    elif opcao == "2":
        item = input("Digite o item para remover: ")
        if item in lista:
            lista.remove(item)
            print(f"{item} removido com sucesso!")
        else:
            print("Esse item não está na lista.")
    elif opcao == "3":
        print("Lista de compras:", lista)
    elif opcao == "4":
        print("Saindo...")
        break
    else:
        print("Opção inválida! Tenta de novo")
