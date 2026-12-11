salario = float(input('Digite o valor: R$'))
if salario<=280:
    print('Teve um reajuste de 20%:',salario*1.2)
elif salario<=0:
    print('seu salario é negativo ou nulo')
else:
    print('teve um reajuste de 15%',salario*1.15)