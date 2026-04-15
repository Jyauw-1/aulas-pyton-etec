import os

os.system("cls")
# 1 Etapa - Realizar as entradas
print("Seja Bem vindo ao boletim virtual!")

nota01 = float(input("entre com a primeira nota:"))
nota02 = float(input("entre com a segunda nota:"))
nota03 = float(input("entre com a terceira nota:"))
# 2 Etapa - Processamento
media = (nota01 + nota02 + nota03) / 3

if(media >= 6):
    print("Você esta Aprovado!")

elif(media >= 4 and media <+ 5):
    print("O aluno está de Recuperaçao!")

else:
    print("Você foi Reprovado!")



# 3 etapa - Saida - exibir o resultado
print(f"sua média foi {media}")