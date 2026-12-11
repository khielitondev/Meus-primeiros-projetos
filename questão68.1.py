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
    tipo = str(input('Par ou impar? [P/I]')).upper().strip()[0]
    print('Você jogou {} e o computador jogou {}. o resultado deu {}'.format(jogador,computador,total))
    if tipo=='P':
       if total%2==0:
        print('Você venceu')
        v+=1
       else:
          print('Você perdeu. Fim do programa')
          break
    if tipo=='I':
       if total%2==1:
          print('Você venceu')
          v+=1
       else:
          print('Você perdeu. Fim do programa')
          break
print('Programa encerrado, O jogador teve {} vitorias'.format(v))
          

           
