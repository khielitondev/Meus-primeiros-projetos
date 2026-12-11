num = int(input('Digite um número inteiro: '))
divisiões = 0
for i in range(1,num+1):
    if num%i==0:
     divisiões+=1
if divisiões==2:
   print(f'{num} é um número primo')
else:
   print(f'{num} não é um número primo')