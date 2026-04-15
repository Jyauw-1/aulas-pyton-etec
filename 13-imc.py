import os
os.system("cls")



peso = float(input("Entre com o seu peso:"))
altura= float(input("Entre com sua altura:"))

imc = peso / (altura ** 2)

print (f"\n Seu IMC é :{imc:.2f}")

if imc < 16.9 :
    print("muito abaixo do peso")
elif 17 <=imc <= 18.4:
    print("abaixo de peso")
elif 18.5 <=imc <= 24.9:
    print("peso normal")

elif 25 <=imc <= 29.9:
    print ("acima do peso")
elif 30 <=imc <= 34.9:
    print ("obesidade 1")
elif 35 <=imc <= 40:
    print("obesidade 2")
else:
    print("obesidade 3")

 