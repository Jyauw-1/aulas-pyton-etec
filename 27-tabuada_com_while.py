import os 
os.system ("cls")

print("Super Tabuada com While!")

numero = int(input("Digite um Número :"))
intevalo = int(input("digite o fim do intervalo:"))
contador = 0

while(contador <= intevalo):
    resultado = numero * contador
    print(f"{numero} x {contador}= {resultado}")
    contador+=1