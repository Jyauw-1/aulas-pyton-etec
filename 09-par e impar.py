import os
os.system("cls")

print("Atividade par e impar")

numero = float(input("digite o numero inteiro:"))

if (numero)  % 2 == 0:
    print(f"O número {numero} é PAR")
else:
    print(f"O número {numero} é IMPAR")