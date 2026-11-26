def calcula_bonus(v, s):
    b = v * 0.10
    s = s + b
    return b, s
    


# Inicio do codigo
META = 12000    

venda = float(input('Informe a venda do vendedor: '))
salario = float(input('Informe o salário: '))

if venda >= META:
#Chama a função p/ bonus de 10%
    bonus, novo_salario = calcula_bonus(venda, salario)
    print(f'\nValor do Bônus R$ {bonus}\nSalário com bonus R$ {novo_salario}')

else:
    print(f'Sem Bônus\nSalário: R$ {salario}')




