import os
os.system("cls")

nivel = int(input("Informe o nível do professor (1, 2 ou 3): "))
horas_semanais = float(input("Informe a quantidade de aulas por semana: "))

# Lógica para definir o valor da hora/aula
if nivel == 1:
    valor_hora = 12.00
elif nivel == 2:
    valor_hora = 17.00
elif nivel == 3:
    valor_hora = 25.00
else:
    valor_hora = 0

    salario_final = valor_hora * horas_semanais
if valor_hora >0:
        salario_final = valor_hora * horas_semanais
        print(f"\nO salário do professor nível {nivel} é: R$ {salario_final:.2f}")
else:
    print("\nNível inválido! Por favor, escolha entre 1, 2 ou 3.")