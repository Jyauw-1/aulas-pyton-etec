import os
os.system("cls")

print("atividade - Calculadora")

numero01 = float(input("Digite o primeiro número:"))
numero02 = float(input("digite o segundo número:"))
print("Escolha uma das operações")
print("+ - Adição")
print("- - Subtração")
print("* - Multiplicação")
print("/ - Divisão")

operacao = input("informe a operação:")

if(operacao =="+"):
    resultado = numero01 + numero02  
    
elif(operacao =="-"):
    resultado = numero01 - numero02
     
elif(operacao == "*"):
    resultado = numero01 * numero02

elif(operacao == "/"):
    resultado = numero01 / numero02

else:
    print("Operação inválida!")

print("=" * 30)
print(f"Operação escolhida: {operacao}")
print(f"Resultado: {resultado}")

