
import funcoes

funcoes.limpar_tela()



print("manipulando funções com Python")

resposta = "sim"

while(resposta =="sim"):
    funcoes.limpar_tela()
    
    #Chamando a funçâo exibir_menu
    funcoes.exibir_menu()

    opcao = int(input("escolha uma da opções:"))

    numero01 = float(input("digite o Primeiro numero :"))
    numero02 = float(input("digite o segundo numero :"))

    if(opcao ==1):
        #chamar a funçao somar
        total = funcoes.somar(numero01,numero02)
        print(f"A Soma é: {total}")
    elif(opcao == 2):
        #chamar a função subtrair"
        print(f"A Subtraçao é: {funcoes.subtrair(numero01 , numero02)}")
    elif(opcao == 3):
        print(f"A Multiplicaçao é: {funcoes.multiplicar(numero01 , numero02)}")
    elif(opcao == 4):
        print(f"A Divisao é: {funcoes.dividir(numero01 , numero02)}")
    else:
        print("Operaçao invalida")

    resposta = input("deseja executar novamente? Sim ou Nao :")