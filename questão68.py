from random import randint
print('-=-'*20)
print('VAMOS JOGAR PAR OU IMPAR')
print('-=-'*20)
v = 0
while True:
    jogador = int(input('Digite um número:'))
    computador = randint(0,10)
    total = jogador+computador
    print('-=-'*20)
    tipo = str(input('Par ou impar? [P/I]')).upper().strip()
    print('Você jogou {} e o computador jogou {}. A soma total foi {}'.format(jogador,computador,total))
    if tipo =='P':
        if total%2==0:
          print('Você venceu')
          v+=1
        else:
            print('Você perdeu')
            break
    elif tipo =='I':
        if total%2==1:
            print('Você venceu')
            v+=1
        else:
            print('Você perdeu')
            break
print('Vamos jogar novamente...')
print('GAME OVER. Você venceu {} vezes.'.format(v))


   
