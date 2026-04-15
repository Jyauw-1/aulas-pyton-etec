import os

os.system("cls")
quantia_dollar = float (input("entre com uma quantia de dollar ($): "))

cotacao_dollar= float(input("digite a cotaçao do dollar hoje em dia ($) :"))

total_em_reais = quantia_dollar * cotacao_dollar

print(f"O valor total em reais será R$ {total_em_reais:.2f}")
