print('Gerador de PA')
print('-='*10)
primeiro = int(input('Digite o primeiro termo:'))
razão = int(input('Digite a razão da PA:'))
termo = primeiro
cont = 1
total = 0
mais = 10
while mais!=0:
  total = total+mais
  while cont<=total:
      print('{} →'.format(termo),end='')
      termo+=razão
      cont+=1
  print('PAUSE')
  mais = int(input('Quanto mais termos você quer a mais? '))
print('Progressão finalizada. E total de termos foi {}'.format(total))