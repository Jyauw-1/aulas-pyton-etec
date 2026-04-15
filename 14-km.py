import os
os.system ("cls")

km=float(input("digite a distancia em km:"))
litros = float(input("digite  a quantida de litros gastos:"))

consumo = km / litros
print(f"O consumo medio do carro é de {consumo:.2f}km/l")
