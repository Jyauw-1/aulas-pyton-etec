import os
os.system ("cls")

tempo = float(input("Digite o Tempo de estudo por dia:"))

if tempo <=2:
    print("pouco tempo de estudo")
elif tempo <= 4:
    print ("tempo normar de estuodo")
else:
    print ("muito tempo de estudo")