import os
os.system 

# Sistema de Caixa Eletrônico - Desafio Etec
# Professor: Caio Malheiros

# Inicialização do saldo
saldo = 1000.0

print("--- Bem-vindo ao Banco  ---")

while True:
    # Exibição do Menu
    print("MENU DE OPERAÇÕES:")
    print("1 → Ver saldo")
    print("2 → Depositar")
    print("3 → Sacar")
    print("4 → Sair")
    
    opcao = input("Escolha uma opção: ")

    # Lógica de Decisão
    if opcao == '1':
        print(f"Seu saldo atual é: R${saldo:.2f}")

    elif opcao == '2':
        valor_deposito = float(input("Digite o valor do depósito: R$"))
        if valor_deposito > 0:
            saldo += valor_deposito
            print(f"Depósito de R${valor_deposito:.2f} realizado com sucesso!")
        else:
            print("Operação inválida. O valor deve ser positivo.")

    elif opcao == '3':
        valor_saque = float(input("Digite o valor do saque: R$"))
        
        # Verificação de saldo suficiente
        if valor_saque <= saldo:
            if valor_saque > 0:
                saldo -= valor_saque
                print(f"Saque de R${valor_saque:.2f} realizado. Retire seu dinheiro.")
            else:
                print("Valor inválido para saque.")
        else:
            print("Erro: Saldo insuficiente para realizar esta operação.")

    elif opcao == '4':
        print("Encerrando o sistema. Obrigado por utilizar o Banco !")
        break # Sai do loop while

    else:
        print("Opção inválida! Por favor, escolha um número de 1 a 4.")

print("--- Sessão Finalizada ---")