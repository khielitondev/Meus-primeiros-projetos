a = int(input('Digite um valor:'))
b = int(input('Digite o segundo valor:'))
c = int(input('Digite o terceiro valor:'))
#verificado o maior
maior = a
if b>a and b>c:
 maior = b
 if c>a and c>b:
  maior = c
  #verificado o menor
  menor = a
if b<a and b<c:
 menor = b
if c<a and c<b:
 menor = c
 print('O maior valor é {} e o menor valor {}'.format(maior,menor))
 
 