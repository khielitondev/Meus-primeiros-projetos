from random import randint
from time import sleep
lista = list()
jogo = list()
print('-='*30)
print('           JOGA NA MEGA SENA     ')
print('-='*30)
quant = int(input('Quantos jogos você deseja que eu sorteie ? '))
tot = 1
while tot<=quant:
    cont = 0
    while True:
        num = randint(1,60)
        if num not in lista:
            lista.append(num)
            cont +=1
        if cont >=6:
            break
    lista.sort()
    jogo.append(lista[:])
    lista.clear()
    tot +=1
print('-='*3, f'SORTEANDO {quant} JOGOS','-='*3)
for i, l in enumerate(jogo):
     print(f' jogo{i+1}{l}')
     sleep(2)
print('-='*5,'<BOA SORTE>', '-='*5)