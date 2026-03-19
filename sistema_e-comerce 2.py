nome = input("\nDigite seu Nome: ")
idade = int (input("Qual sua idade: "))
print ("\n\nCalculadora de IMC")

peso = float(input("\nDigite seu peso (kg): "))
altura = float(input("Digite sua altura (m): "))

print("\nPeso informado: " + str(peso))
print("Altura informada: " + str(altura))

imc = peso / altura ** 2

print("IMC calculado: " + str(imc))

if imc < 18.5:
    print ("Classificação: Abaixo do peso\n\n")

elif imc >= 18.5 and imc <= 24.9:
    print ("Classificação: Peso normal\n\n")

elif imc >= 25 and imc <= 29.9:
    print ("Classificação: Sobrepeso\n\n")

elif imc >= 30 and imc <= 34.9:
    print ("Classificação: Obesidade Grau I\n\n")

elif imc >= 35 and imc <= 39.9:
    print ("Classificação: Obesidade Grau II (Severa)\n\n")

elif imc > 40:
    print ("Classificação: Obesidade Grau III (Mórbida)\n\n")

elif peso and altura <= 0:
    print ("Valores inválidos, tente novamente. \n\n")