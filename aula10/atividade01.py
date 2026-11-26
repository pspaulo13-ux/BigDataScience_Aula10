def calcula_peso(p):    
    p = p - 100
    p = p * 4
    return p


REGULAMENTO_KG = 100

peso = float(input('Informe o peso do produto: '))   

if peso > REGULAMENTO_KG:
    calcula_multa = calcula_peso(peso)
    print(f'\nMulta: R${calcula_multa:.2f} ')

else:
    print(f'Sem Multa\nPeso: {peso} Kg')
    




