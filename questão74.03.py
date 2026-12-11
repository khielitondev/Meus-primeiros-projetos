from random import randint
valor = (randint(1,10), randint(1,10),randint(1,10),randint(1,10),randint(1,10))
print('Os valores que foram sorteados foi:',end=' ')
for n in valor:
    print(f'{n}',end=' ')
print('-='*30)
print(f'\n O maior valor foi {max(valor)}')
print('-='*30)
print(f'O menor valor foi {min(valor)}')
