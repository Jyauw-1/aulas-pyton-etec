import os 

# sistema principal 

os.system("cls")




def exibir_catalogo(filmes):
    os.system("cls")
    print("   catalogo de filmes   ")

    for item in filmes:
        print(f"titulo: {item['titulo']}")
        print(f"genero: {item['genero']}")
        print(f"média: {item['média']}")
        print(f"classificação: {item['classificaçao']}")
        
        if(item['disponivel'] == True):
            status = "Disponivel para Alugar"
        else:
            status = f"Alugado pelo cliente {item['cliente']}"
        
        print(f"Status: {status}")

        print("=====================")









def alugar_filme(filmes):
    titulo = input("digite o nome do filme: ")

    for item in filmes:
        if item['titulo'].lower() == titulo.lower():

            if(item['disponivel'] == True):
                nome= input("Nome do Cliente")
                item['disponivel'] = False
                item['cliente'] = nome
                print("Filme Alugado com sucesso!")
            else:
                print(f"Filme ja Alugado pelo cliente{item['cliente']}")
            return

def carregar_menu_cliente():
    os.system("cls")
    print("=== Menu Do Cliente ===")
    print("[1] - Ver catalogo")
    print("[2] - Alugar Filme")
    print("[3] - Devolver filme")
    print("[4] - Voltar")

    op = int(input("Escolha uma opção:"))

    if(op == 1):
        exibir_catalogo()
        input("pressione Enter para Continuar..")
    elif(op == 2):
        alugar_filme()





def carregar_menu_adimin():
    os.system("cls")
    print(" autenticação ")
    usuario = input("digite seu nome de usuario:  ")
    senha = input("informe sua senha:  ")

    if(usuario != "adimin" and senha != 123):
        input("acesso negado")
        return
    
    while True:
        os.system("cls")
        print("MENU DO ADIMINISTRADOR")
        print("[1] - cadastrar filme")
        print("[2] - ver catalogo")
        print("[3] - top e flop")
        print("[4] - voltar")

        op = int(input("selecione uma opção:  "))

        if(op == 1):
            os.system("cls")
            print("cadastro dos filmes")
            titulo = input("titulo do filme:  ")
            genero = input("genero do filme:  ")

            filme = {

                "titulo": titulo,
                "genero": genero,
                "avaliacoes": [],
                "media": 0,
                "classificacao": "sem avaliações",
                "disponivel": True,
                "cliente": None,

            }

            filmes.append(filme)
            print("filme colocado com sucesso")
            input("pressione ENTER  para continuar....")

        elif(op == 2):
            exibir_catalogo(filmes)
            input("pressione ENTER para continuar")
        
       


        elif(op == 4):
            break



# listas de filmes - banco de dados

filmes = []

while True:
    os.system("cls")

    print("BEM VINDO A LOCADORA CINEFLIX ")
    print("[1] - entrar como cliente")
    print("[2] - entrar como administrador")
    print("[3] - sair")

    op = int(input("escolha uma opção:   "))

    if(op == 1):
        print("entrou como cliente")
        carregar_menu_cliente()  

    elif(op == 2):
        carregar_menu_adimin()
        

    elif(op == 3):
        print("obrigado por usar o sistema")
        input("pressione <enter> para sair...")
        break