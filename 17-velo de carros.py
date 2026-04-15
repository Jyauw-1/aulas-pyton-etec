import os
os.system("cls")

velocidade=float(input("Digite a velocidade do carro em Km/h:"))

if velocidade >= 80:
    print("Multado")
else:
    print("dentro do limite")