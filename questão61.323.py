print('GERADOR DE PA')
print('-='*20)
primeiro  = int(input('Digite o primeiro termo: '))
razão = int(input('Digite a razão: '))
termo = primeiro
cont = 1
total = 0
mais = 17
while mais!=0:
    total = total+mais
    while cont<=total:
       print('{} →'.format(termo),end='')
       termo+=razão
       cont+=1
    print('PAUSE')
    mais = int(input('Quantos termos a mais você quer? '))
print('Fim da progressão. E o total de termos foi {}'.format(total))