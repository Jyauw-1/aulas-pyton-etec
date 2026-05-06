
import os

def limpar_tela():
    os.system("cls")

def exibir_menu():
    print ("=== Menu do Programa ===")
    print ("[1] - Somar")
    print ("[2] - Subtrair")
    print ("[3] - Multiplicar")
    print ("[4] - Dividir")

def somar(numero01,numero02):
    resultado = numero01 + numero02
    return  resultado
def subtrair(numero01,numero02):
    resultado = numero01 - numero02
    return resultado
def multiplicar(numero01,numero02):
    resultado = numero01 * numero02
    return resultado
def dividir(numero01,numero02):
    resultado = numero01 / numero02
    return resultado


