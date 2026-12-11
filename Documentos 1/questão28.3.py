from random import randint
computador = randint(0,10)
print('-=-'*30)
print('Vou pensar em um  número de 0 a 10... Tente adivinhar')
print('-=-'*30)
acertou = False
tentativas = 0
while not acertou:
    jogador = int(input('Qual foi o número que eu pensei? '))
    tentativas +=1
    if jogador==computador:
        acertou = True
    else:
        if jogador>computador:
            print('Menos...Tente mais uma vez')
        elif jogador<computador:
            print('Mais...Tente mais uma vez')
print('Você acertou, o número que eu pensei foi {} e a quantidade tentativas foi {}'.format(computador,tentativas))