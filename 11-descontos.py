import os

os.system("cls")

# 1 Passo = Variaveis e Entradas
print("Calculadora de Descontos")

nome_produto = input ("Entre com o nome do produto:")
quantidade = int(input ("entre com a quantidade do produto:"))
preco = float(input("Entre com o preço do produto:"))

                                 
#2 Passo - Processamento
total= quantidade * preco

if quantidade <= 5:
    desconto = total * 2 / 100
elif quantidade >5 and quantidade <= 10:
    desconto = total * 3 / 100
else: 
    desconto = total * 5 / 100

total_pagar = total - desconto 

# 3 Passo - Exibir a saída
print("======================")
print(f"Preço Original: R$ {preco}")
print(f"total: R$ {total}")
print(f"Total a pagar: R$ {total_pagar}")
input("Pressione a tecla <Enter> para finalizar...")