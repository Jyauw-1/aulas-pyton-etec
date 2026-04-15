import os
os.system("cls")

veiculo = input("Digite o tipo de veiculo:")

if veiculo == "carro":
    print("pagar R$ 10")
elif veiculo == "moto":
    print("pagar R$ 5")
elif veiculo == "caminhao":
    print("pagar R$20")
else:
    print("tipo invalido")