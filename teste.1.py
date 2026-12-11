from random import randint
from time import sleep
computador = randint(1,100)
acertou = False
tentativas = 0
print('-='*20)
print('Pensei em um número entre 1 e 100')
while not acertou: 
    jogador = int(input('Digite um palpite: '))
    tentativas+=1
    if computador ==jogador:
     print(f'PARABÉNS!!! VOCÊ ACERTOU NA TENTATIVA {tentativas}')
     acertou = True
    elif jogador<computador:
        print('Mais....Chute um pouco mais alto')
    elif jogador>computador:
        print('Menos....Chute um pouco mais baixo')
sleep(1)
print(f'Você chutou {jogador} e o computador escolheu {computador}')
print(f'A quantidade de tentativas foi {tentativas}')