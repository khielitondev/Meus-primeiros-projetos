import math
a = int(input('Digite o valor de A:'))
b = int(input('Digite o valor de B:'))
c = int(input('Digite o valor de C:'))
d = (b)**2 - 4*a*c
x1 = (-b + math.sqrt(d))/2*a
x2 = (-b - math.sqrt(d))/2*a
print('o valor de x1 é:',x1)
print('O valor de x2 é:',x2)
if a == 0:
  print('Então não é uma equação do segundo grau')
elif d<0:
  print('Então não possuem raizes rais')
elif d==0:
  print('Então a equação só possui uma raiz real')
else:
  print('O delta é positivo e possui duas raizes reais')