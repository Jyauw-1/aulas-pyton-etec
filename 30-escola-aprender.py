import os
os.system("cls")

resposta = "sim"

while True:
    os.system("cls")

    print("==== Menu ====")
    print ("[1] - Calcular o Salario")
    print ("[2] - Sair do programa")

    opcao = int(input("Escolha uma opção:"))

        #Verificando qual foi a opçao escolhida
    if(opcao == 1):
        os.system("cls")




        print("exemplo com while - Salario do professor")
        print ("qual é o nivel do professor")
        print("[1]- Nivel 1")
        print("[2]- Nivel 2")
        print("[3]- Nivel 3")
       
        nivel = int(input("Escolha um nivel:"))

        if(nivel >=4):
            print("Nivel invalido!")
            input("pressione <enter> Para Continuar...")
            continue
        else:
            qtd_aulas = int(input("informe a qtd de aulas mensais:"))

        if(nivel == 1):
            salario = qtd_aulas * 12
        elif(nivel == 2):
            salario = qtd_aulas * 17
        elif(nivel == 3):
            salario = qtd_aulas * 25
        
        else:
            print("Nivel invalido!")
            input("pressione <enter> Para Continuar...")
            continue

        print(f"O salario do professor será: {salario}")
        input("Pressione <enter> para continuar... ")
        
    elif(opcao == 2):
        input("Pressione Enter para encerrar o programa...")
        break
    print("finalizou o programa!")
