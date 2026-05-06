import os
os.system ("cls")

def exibir_menu():
    print("[1] REAL para Dolar")
    print("[2] DOLAR para Real")
    print("[3] Sair")

def converter_real_para_dolar(quantia_real, taxa_dolar):
    total_dolar = quantia_real / taxa_dolar
    return total_dolar

def converter_dolar_para_real(quantia_dolar, taxa_real):
    total_reais = quantia_dolar * taxa_real

    return total_reais

def sair():
    input("Obrigado por utilizar o sistema, pressione <enter> para sair...")
    exit()

while True:
    os.system("cls")
    print("Seja Bem Vindo ao coversor de moedas!")
        
    exibir_menu()


    opcao =int(input("Escolha uma opção:")) 

    if(opcao == 1):
        os.system("cls")
        print("=== conversao de real para Dolar ===")
        quantia_real = float(input("informe a quantia de R$:"))
        taxa_dolar = float(input("informe a cotaçao do dolar $:"))

        total_dolar = converter_real_para_dolar(quantia_real,taxa_dolar)

        print(f"O total de dolares convertidos é: ${total_dolar}")

    elif(opcao == 2):
        os.system("cls")
        print("=== conversao de Dolar para Real ===")
        quantia_dolar = float(input("informe a quantia de $:"))
        taxa_real = float(input("informe a cotaçao do real R$:"))

        total_reais = converter_dolar_para_real(quantia_dolar, taxa_real)

        print(f"O total de reais convertido é : R${total_reais}")
        break
    elif(opcao ==3):
        sair()