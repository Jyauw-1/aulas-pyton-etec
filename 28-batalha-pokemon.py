import os
import random
import time


os.system ("cls")



vida_jogador = 100
vida_inimigo = 100

print ("Bem vindo a Batalha pokemon!")
nome = input("Digite Seu Nome:")

while(vida_jogador > 0 and vida_inimigo > 0):

    os.system("cls")

    print(f"Vida: {vida_jogador} | Vida inimigo {vida_inimigo}") 
    print("Faça sua jogada")
    print("[1] - Atacar! ")
    print("[2] - Defender! ")
    print("[3] - Fugir! ")

    op_jogador = int(input("Escolha um opção:"))
    op_inimigo = random.randint (1,3)

       # Jogador
    
    if (op_jogador == 1):
            vida_inimigo -= 10

    elif (op_jogador == 2):
            vida_jogador += 5

    elif (op_jogador == 3):
        print("Voce fugiu") 

    print("inicicando a jogada do inimigo em 3 segundos...")
    time.sleep(3)
    
       # Inimigo 

    if (op_inimigo == 1):
        print(f"O inimigo escolheu: Atacar")
        time.sleep(3)
        vida_jogador -= 10



    elif (op_inimigo == 2):
        print("O inimigo escolheu: Curar")
        time.sleep(3)
        vida_inimigo += 5

    elif (op_inimigo == 3):
         print("O inimigo escolheu: Fugir")
         vida_inimigo = 0
         time.sleep(3)

         #ganhador
    if (vida_jogador > vida_inimigo):
         print("Parabéns voce Venceu!")
    else:
         print("(Game-Over) Voce Perdeu  ")