import sys

# Lista para armazenar as tarefas
tarefas = []

def exibir_menu():
    print("\n=== Gerenciador de Tarefas ===")
    print("1. Adicionar nova tarefa")
    print("2. Exibir tarefas existentes")
    print("3. Marcar tarefa como concluída")
    print("4. Sair")

def adicionar_tarefa():
    tarefa = input("Digite a descrição da nova tarefa: ")
    tarefas.append({"descricao": tarefa, "concluida": False})
    print("Tarefa adicionada com sucesso!")

def exibir_tarefas():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return
    print("\nLista de Tarefas:")
    for idx, tarefa in enumerate(tarefas, start=1):
        status = "Concluída" if tarefa["concluida"] else "Pendente"
        print(f"{idx}. {tarefa['descricao']} [{status}]")

def marcar_concluida():
    exibir_tarefas()
    if not tarefas:
        return
    try:
        indice = int(input("Digite o número da tarefa concluída: "))
        if 1 <= indice <= len(tarefas):
            tarefas[indice - 1]["concluida"] = True
            print("Tarefa marcada como concluída!")
        else:
            print("Número de tarefa inválido.")
    except ValueError:
        print("Entrada inválida. Por favor, digite um número.")

def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            adicionar_tarefa()
        elif opcao == "2":
            exibir_tarefas()
        elif opcao == "3":
            marcar_concluida()
        elif opcao == "4":
            print("Encerrando o programa. Até logo!")
            sys.exit()
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
