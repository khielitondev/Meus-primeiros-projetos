n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
n3 = int(input('Digite outro número: '))
n4 = int(input('Digite outro número: '))
conta = (n1,n2,n3,n4)
cont=0
print(f'O valores digitados foram {conta}')
print(f'O número 9 aparece {conta.count(9)} vezes')
if 3 in conta:
  print('O número 3 aparece na posição {}'.format(conta.index(3)+1))
else:
   print('O 3 não apareceu nenhuma vez')
if n1%2==0:
   cont+=1
else:
   if n2%2==0:
      cont+=1
   if n3%2==0:
      cont+1
      if n4%2==0:
         cont+=1
print(f'Os valores pares digitados foram {cont}')

