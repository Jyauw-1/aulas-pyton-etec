import os

os.system("cls")
print("atividade - hab")
idade = int(input("degite sua idade:"))

if(idade >= 18):
    habilitacao = input("possui habilitaçao (Sim) ou (Nao)").upper
    if(habilitacao == "SIM"):

      print("o usuario pode dirigir!")
    else:
        print("Voce nao possui habilitaçao para dirigir!")
else:
    print("voce nao pode dirigir")