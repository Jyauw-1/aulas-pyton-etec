import os
os.system("cls")

estoque=float(input("quantos produtos em estoque:"))
if estoque <=5:
    print("estoque baixo")
else:
    print("estoque ok")