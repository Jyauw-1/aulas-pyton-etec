import os
os.system ("cls")

print("Atividade de positivo ou negativo")
numero=float(input("digite o número:"))

if numero > 0:
    print(f"O número {numero} é positivo")
elif numero < 0:
    print(f"O número {numero} é Negativo")
else:  
    print(f"O número {numero} é zero")