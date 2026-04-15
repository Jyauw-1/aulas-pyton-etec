import os
os.system("cls")

cor_semaforo = input("digite a cor do semaforo:")

if cor_semaforo == "verde":
    print("Pode passar!!")
elif cor_semaforo == "amarelo":
    print("Atençao !!")
elif cor_semaforo == "vermelho":
    print("PARE !!")
else:
    print ("Cor invalida")