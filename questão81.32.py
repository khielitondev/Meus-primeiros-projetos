valores = []
while True:
    valores.append(int(input('Digite um valor: ')))
    resp = str(input('Deseja continuar? [S/N]: '))
    if resp not in 'Ss':
        break
print('-='*30)
print(f'A quantidade de elementos digitados foram {len(valores)}')
valores.sort(reverse=True)
print(f'Os valores em ordem decrescente é {valores}')
if 5 in valores:
    print('O 5 faz parte dos elementos ')
else:
    print('O 5 não faz parte dos elementos')

