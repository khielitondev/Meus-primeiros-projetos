from math import factorial
num = int(input('Digite um núumero:'))
c = num
f=1
print('Calculado o fatoriral de {}! = '.format(num),end='')
while c>0:
    print('{}'.format(c),end='')
    print(' x 'if c>1 else '=',end='')
    f*=c
    c-=1
print('{}'.format(f))
    