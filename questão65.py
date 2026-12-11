resp = 'S'
soma = quantidade = media = 0
while resp in 'Ss':
    num = int(input('Digite um número:'))
    soma+=num
    quantidade +=1


    resp = str(input('quer continuar ? [S/N]')).upper().strip()[0]
media = soma/quantidade
print('Você digitou {} e a media deles é {}'.format(quantidade,media))