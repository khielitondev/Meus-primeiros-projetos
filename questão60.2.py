from math import factorial
n = int(input('Digite um número pra calcular o fatorial:'))
c=n
f=1
print('O calculo do fatorial {}! = '.format(n),end='')
while c>0:
    print('{}'.format(c),end='')
    print(' x ' if c>1 else '=',end='')
    f=f*c
    c-=1
print('{}'.format(f))