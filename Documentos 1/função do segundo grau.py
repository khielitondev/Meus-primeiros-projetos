import math
a = int(input('Digite o valor de a:'))
b = int(input('Digite o valor de b:'))
c = int(input('Digite o valor de c:'))
d = (b)**2 -4*a*c
x1 =( -b + math.sqrt(d))/2*a
x2 =( -b - math.sqrt(d))/2*a
print('o valor de x1:',x1)
print('o valor de x2:',x2)