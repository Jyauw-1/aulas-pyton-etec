import os
os.system("cls")
import random 
sorteado = random.randint (1, 10)
palpite = int(input("digite seu palpite (1 a 10):"))

if palpite == sorteado:
    print("acertou")
else:
    print(f"Errou! o numero era: {sorteado}")