def menu_interativo():
    while True:
        print("\nMenu Interativo:")
        print("1 - Dizer Olá")
        print("2 - Falar sobre Python")
        print("3 - Encerrar o programa")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            print("Olá, tudo bem?")
        elif opcao == "2":
            print("Estudando Python é legal!")
        elif opcao == "3":
            print("Programa encerrado.")
            break
        else:
            print("Opção inválida.")

# Chamada da função
menu_interativo()