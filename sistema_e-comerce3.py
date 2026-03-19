print("\n\n\nCalculadora de Imposto de Renda ")

nome = input("\nDigite seu nome: ")
renda_anual = float(input("Digite sua renda anual (R$): "))

if renda_anual <= 31680.00:
    aliquota = 0
    imposto = 0
    
if renda_anual >= 31681.00 and renda_anual <= 50000.00:
    aliquota = 7.5
    imposto = float(renda_anual * 0.075)

elif renda_anual >= 50001.00 and renda_anual <= 80000.00: 
    aliquota = 15
    imposto = float(renda_anual * 0.15)

elif renda_anual >= 80001.00 and renda_anual <= 12000.00:
    aliquota = 22.5
    imposto = float(renda_anual * 0.225)

elif renda_anual > 12000.00:
    aliquota = 27.5
    imposto = float(renda_anual * 0.275)

renda_liquida = renda_anual - imposto


print ("\nNome: " + str(nome))
print ("Renda Anual: R$ " + str(renda_anual))
print ("Alíquota Aplicada: " + str(aliquota) +"%")
print ("Imposto Devido: R$ " + str(imposto))
print ("Renda Líquida: R$ " + str(renda_liquida) +"\n\n\n")