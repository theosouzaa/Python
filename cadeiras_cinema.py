# Sistema de Reservas de Cadeiras de Cinema

class Cinema:
    def __init__(self):
        self.salas = {}

    def adicionar_sala(self, numero_sala, filme):
        if numero_sala not in self.salas:
            self.salas[numero_sala] = {
                "filme": filme,
                "cadeiras": {i: None for i in range(1, 101)}
            }
        else:
            print(f"Sala {numero_sala} já existe.")

    def reservar_cadeira(self, numero_sala, nome, numero_bilhete, cadeira):
        if numero_sala not in self.salas:
            print(f"Sala {numero_sala} não encontrada.")
            return

        sala = self.salas[numero_sala]
        if cadeira < 1 or cadeira > 100:
            print("Número de cadeira inválido. Escolha entre 1 e 100.")
            return

        if sala["cadeiras"][cadeira] is None:
            sala["cadeiras"][cadeira] = {"nome": nome, "bilhete": numero_bilhete}
            print(f"Cadeira {cadeira} reservada com sucesso para {nome}.")
        else:
            print(f"Cadeira {cadeira} já está ocupada.")

    def exibir_salas(self):
        for numero_sala, info in self.salas.items():
            print(f"Sala {numero_sala} - Filme: {info['filme']}")

    def exibir_cadeiras(self, numero_sala):
        if numero_sala not in self.salas:
            print(f"Sala {numero_sala} não encontrada.")
            return

        sala = self.salas[numero_sala]
        print(f"Cadeiras da Sala {numero_sala} - Filme: {sala['filme']}")
        for cadeira, reserva in sala["cadeiras"].items():
            status = "Livre" if reserva is None else f"Ocupada por {reserva['nome']}"
            print(f"Cadeira {cadeira}: {status}")


# Programa principal
cinema = Cinema()

while True:
    print("\n--- Sistema de Cinema ---")
    print("1. Adicionar Sala")
    print("2. Reservar Cadeira")
    print("3. Exibir Salas")
    print("4. Exibir Cadeiras de uma Sala")
    print("5. Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        numero_sala = input("Número da sala: ")
        filme = input("Filme em exibição: ")
        cinema.adicionar_sala(numero_sala, filme)
    elif opcao == "2":
        numero_sala = input("Número da sala: ")
        nome = input("Nome do cliente: ")
        numero_bilhete = input("Número do bilhete: ")
        cadeira = int(input("Número da cadeira (1-100): "))
        cinema.reservar_cadeira(numero_sala, nome, numero_bilhete, cadeira)
    elif opcao == "3":
        cinema.exibir_salas()
    elif opcao == "4":
        numero_sala = input("Número da sala: ")
        cinema.exibir_cadeiras(numero_sala)
    elif opcao == "5":
        print("Encerrando o sistema...")
        break
    else:
        print("Opção inválida. Tente novamente.") 
        elif opcao == "6":
            numero_sala = input("Número da sala: ")
            if numero_sala not in cinema.salas:
                print(f"Sala {numero_sala} não encontrada.")
            else:
                sala = cinema.salas[numero_sala]
                cadeiras_reservadas = sum(1 for reserva in sala["cadeiras"].values() if reserva is not None)
                print(f"Número de cadeiras reservadas na Sala {numero_sala}: {cadeiras_reservadas}")