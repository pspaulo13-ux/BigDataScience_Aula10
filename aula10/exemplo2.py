def dobro (x):
    return x * 2

def triplo (x):
    return x * 3

def quadrado  (x):
    return x ** 2

valor = float(input("Digite um valor: "))

from auxiliar.funcoes import dobro, triplo, quadrado #tras as funções do arquivo funcoes.py

print("""
[2] Dobro
[3] Triplo  
[4] Quadrado
""")

opcao = int(input("Escolha uma opção: "))

match opcao:
    case 2:
        resultado = dobro(valor)
        #print(f'\nDobro: {dobro_num}')
    case 3:
        resultado = triplo(valor)
        #print(f'\nTriplo: {triplo_num}')
    case 4:
        resultado = quadrado(valor)
        #print(f'\nQuadrado: {quadrado_num}')
    case _:
        resultado = "opção inválida!"
        #print("Opção inválida!")

print(f'\nResultado: {resultado}')



