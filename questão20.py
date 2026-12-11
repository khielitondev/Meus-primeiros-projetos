print('-='*20)
print('         BANCO DO KHIELITON')
print('-='*20)
divida = float(input('Digite quanto você deve: '))
print('''Tabela de emprestimo por parcela: 
[1] 1 parcela sem juros
[3] 3 parcelas com 10 porcentos de juros 
[6]  6 parcelas com 15 porcentos de juros''')
parcelas = int(input('Em quantas parcelas você quer dividir esse valor: '))
if parcelas==1:
    print(f'Sem juros, logo o valor final é {divida}')
elif parcelas ==3:
    valor = divida*0.10
    calculo = (divida+valor)/3
    print(f'Você escolheu dividir em 3 e aumenta 10% do valor, logo o valor é {calculo}')
elif parcelas==6:
    valor = divida*0.15
    calculo = (divida+valor)/6
    print(f'Você escolheu a opção de dividir em 6, aumenta 15% e o valor fica {calculo}')
else:
    print('ERRO!!! Opção invalida')