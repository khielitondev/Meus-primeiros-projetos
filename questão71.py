print('='*30)
print('{:^30}'.format('BANCO KHI'))
print('='*30)
valor = int(input('Que valor você deseja sacar? R$ '))
total = valor
céd =50
totced = 0
while True:
    if total>=céd:
        total-=céd
        totced+=1
    else:
         if totced>0:
          print('Total de {} cedulas de R$ {}'.format(totced,céd))
         if céd==50:
           céd=20
         elif céd==20:
          céd=10
         elif céd==10:
            céd=1
         totced = 0
         if total== 0:
            break
print('='*30)
print('Volte sempre ao banco KHI!!')


