estoque = {}

while True: 
    print ("\n1. Adicionar produto\n2. Atualizar\n3. Exibir estoque\n4. Sair")
    Opção = input("Escolha uma opção: ")
    
    if Opção == "1":
        Produto = input("Nome do produto: ")
        Quantidade = int(input("Quantidade"))
        estoque [Produto] = Quantidade
    elif Opção == "2":
        Produto = input("Nome do produto: ")
        if Produto in estoque: 
            Quantidade = int(input("Nova quantidade: "))
            estoque[Produto] = Quantidade
        else:
            print("Produto não encontrado: ")
    elif Opção == "3":
        print("\nEstoque Atual")
        for Produto, Quantidade in estoque.items():
            print(f"{Produto}: {Quantidade} Unidades")
    elif Opção == "4":
        print ("Encerrando o sistema.")
        break
    else:
        print ("Opção inválida, tente novamente.")
