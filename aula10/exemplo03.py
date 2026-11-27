def soma (x, y):
    return x + y

def subtracao (x, y):
    return x - y

def multiplicacao (x, y):
    return x * y

def divisao (x, y):
    return x / y

from auxiliar.operacoes import soma, subtracao, multiplicacao, divisao #tras as funções do arquivo funcoes.py

valor1 = float(input("Digite o primeiro valor: "))
valor2 = float(input("Digite o segundo valor: "))

import random #Numeros aleatorios
import subprocess # Processos do sistema operacional

subprocess.run("cls", shell=True) #Limpa a tela do terminal

print("""
[1] Soma
[2] Subtração
[3] Multiplicação
[4] Divisão
""")

opcao = int(input("Escolha uma opção: "))

match opcao:
    case 1:
        resultado = soma(valor1, valor2)
    case 2:
        resultado = subtracao(valor1, valor2)
    case 3:
        resultado = multiplicacao(valor1, valor2)
    case 4:
        resultado = divisao(valor1, valor2)
    case _:
        resultado = "opção inválida!"
        #print("Opção inválida!")

print(f'\nResultado: {resultado}')