import os
os.system("cls")

ano=float(input(" digite o ano que voce nasceu:"))

if ano % 4 == 0:
    print("O ano é bissexto:")
else:
    print("O ano não é bissexto")