import os 

# =========================
# ver catalogo
# =========================
def exibir_catalogo(filmes):
    os.system("cls")
    print("=== Catalogo de Filmes ===")





# =========================
# carregar menu admin
# =========================


def carregar_menu_admin():
    os.system("cls")
    print("=== Autentificaçao ===")
    usuario = input("informe seu usuário:")
    senha = input("informe sua Senha:")

    if(usuario != "admin" and senha !="123"):
        input("acesso negado!")
        return

    while True:
        os.system("cls")
        print("=== Menu Administrador ===")
        print("[1] - Cadastar filme")
        print("[2] - Ver catalogo  ")
        print("[3] - Top e Flop   ")
        print("[4] - Voltar        ")

        op= int(input("escolha uma opçao"))

        if(op == 1):
            os.system("cls")
            print("=== Cadastro de filme ")
            titulo = input("titulo do filme:")
            genero = input("informe o Genero:")

        fime = {
            "titulo": titulo,
            "genero": genero,
            "avaliacoes": [],
            "media": 0,
            "classificacao": "sem classificacao",
            "disponivel": True,
            "cliente": None
        }

        filmes.append(filmes)
        print("filme cadastrada com sucesso")
        input("pressione <enter> para continuar")


        
            
        break



# =========================
# Sistema Principal 
# =========================
os.system("cls")

#Lista de filmes (banco de dados)
filmes = []

while True:
    os.system("cls")
    print("=== Bem vindo a locadora Cineflix ===")
    print("[1] - Entrar como Cliente")
    print("[2] - Entrar como administrador")
    print("[3] - Sair")
    op = int(input("Escolha uma opção:"))

    if(op == 1):
        print("Entrou como cliente")
    
    elif(op == 2):
        print("entrou como administrador")
        carregar_menu_admin() 


    elif(op == 3):
        print ("obrigado por utilizar o sistema")
        input("pressione <enter> para sair.")
        break
    
