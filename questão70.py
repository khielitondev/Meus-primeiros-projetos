print('-'*20)
print('MERCADO DO KHIELITON')
print('-'*20)
total = 0
resp = 'S'
while resp in 'Ss':
    produto = str(input('Qual é o produto? '))
    preço = float(input('Digite o valor:'))
    total+=preço
    resp = str(input('Deseja continuar? [S/N] ')).upper().strip()[0]
print('O total foi {}'.format(total))