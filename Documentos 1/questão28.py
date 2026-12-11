from random import randint
computador = randint(0,5)
print('-'*60)
print('Vou pensar em um número de 0 a 5.... Tente adivinhar')
print('-'*60)
jogador = int(input('Qual é o número que eu pensei? '))
if jogador==computador:
    print('PARABÉNS!! Você me ganhou')
else:
    print('Eu ganhei!!Eu pensei no número {} e não no {}'.format(computador,jogador))
