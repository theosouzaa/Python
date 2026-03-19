nome = input("\nDigite seu Nome: ")
idade = int (input("Qual sua idade: "))
compras = input("Quantaas compras você fez: ")
gasto = int (input("Quantos reais você gastou: "))
dias = int (input ("Digite há quantos dias o cliente não faz uma compra: "))

print ("\n\nNome do Cliente: " + (nome))
print ("Total de Compras: " + str(compras))  
print ("Total Gasto: " + str(gasto))

if compras >= 50 and gasto >= 10.000:
    print ("Classificação: Cliente Diamante")

elif compras >= 20 and compras <= 50 or gasto >= 5.000 and gasto <= 10.000:
    print ("Classificação: Cliente Ouro")

elif compras >= 10 and compras <= 19 or gasto >= 1.000 and gasto <= 4.999+99:
    print ("Classificação: Cliente Prata")

elif compras == 1 and compras <= 9 or gasto >= 100 and gasto <= 999+99:
    print ("Classificação: Cliente Bronze")
else:
    print ("Classificação: Cliente Iniciante")


if dias >= 180:
    print ("Status de atividade: Cliente Inativo, envie promoções urgentes!")

elif dias >= 90 and dias <= 179:
    print ("Status de atividade: Cliente quase Inativo, incentive novas compras!") 
else:
    print ("Status de atividade: Cliente Ativo, continue assim, boas compras! \n\n")
