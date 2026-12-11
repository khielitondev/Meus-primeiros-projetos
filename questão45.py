from random import randint
from time import sleep
itens = ('Pedra','papel','tesoura',)
computador = randint(0,2)
print('''Suas opções:
[ 1 ] PEDRA
[ 2 ]PAPEL
[ 3 ]TESOURA''')
jogador = int(input('A jogada que jogador vai escolher é...'))
print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PO!!!')
sleep(1)
print('-='* 11)
print('O computador jogou {}'.format (itens[(computador)]))
print('O jogador jogou {}'.format(itens[(jogador)]))
print('-='*11)
if computador ==0:# O computador jogou pedra
    if jogador ==0:
     print('EMPATOU')
    elif jogador ==1:
        print('JOGADOR GANHOU')
    elif jogador ==2:
        print('O COMPUTADOR GANHOU')
    else:
        print('Jogada invalido')
elif computador ==1:# O computador jogou papel
     if jogador ==0:
        print('O COMPUTADOR GANHOU')
     elif jogador ==1:
        print('EMPATE')
     elif jogador ==2:
        print('O JOGADOR GANHOU')
     else:
        print('Jogada invalido')

elif computador==2:# O computador jogou tesoura
  
    if jogador ==0:
      print('O JOGADOR GANHOU')
    elif jogador ==1:
        print('O COMPUTADOR GANHOU')
    elif jogador ==2:
        print('EMPATE')
    else:
        print('Jogada invalido')