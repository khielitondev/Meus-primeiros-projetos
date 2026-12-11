a = int(input('Digite um número: '))
u = a//1 % 10
d = a//10 % 10
c = a//100 % 10
m = a//1000 % 10
print('Analisado esse número {}'.format(a))
print('a unidade é {}'.format(u))
print('A dezena é {}'.format(d))
print('A centena é {}'.format(c))
print('A milhar é {}'.format(m))