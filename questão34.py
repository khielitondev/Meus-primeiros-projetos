import math
salario = float(input('Digite o salario do funcionario:'))
if salario>1250:
 a = salario*1.10
 print('O salario ficará {:.2f}'.format(a))
else:
    custo = salario*1.15
    print('O salario final ficará {:.2f}'.format(custo))