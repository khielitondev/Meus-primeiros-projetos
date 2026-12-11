Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
n1 = float(input('digite a primeira nota:'))
digite a primeira nota:6.5
n2 = float(input('digite a segunda nota:'))
digite a segunda nota:7.5
n3 = float(input('digite a terceira nota:'))
digite a terceira nota:8.7
n4 = float(input('digite o quarto número:'))
digite o quarto número:5.5
media = (n1+n2+n3+n4)/4
print('A media é:', media)
A media é: 7.05
metros = float(input(' digite o valor em metros:'))
 digite o valor em metros:1.5
centimetros = metros*100
print('metros equivalem a',centimetros,'centimetros')
metros equivalem a 150.0 centimetros
comprimento = float(input('digite o valor em metros:'))
digite o valor em metros:4.5
centimetros = comprimento*100
print('comprimento equivalem a',centimetros,'centrimetos'))
SyntaxError: unmatched ')'
>>> metros = float(input('digite o valor em metros:'))
digite o valor em metros:4.6
>>> centimetros = metros*100
>>> print('metros equivalem a',centimetros,'centimetros')
metros equivalem a 459.99999999999994 centimetros
>>> lado = float(input('diga a medida do lado do quadrado:'))
diga a medida do lado do quadrado:4
>>> area = lado*lado
>>> dobro = lado*2
>>> print('A area do quadrado é:',area)
A area do quadrado é: 16.0
>>> print('o dobro desta area é:',dobro)
o dobro desta area é: 8.0
>>> lado = float(input('informe a medida do lado do quadrado'))
informe a medida do lado do quadrado:4
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    lado = float(input('informe a medida do lado do quadrado'))
ValueError: could not convert string to float: ':4'
>>> lado = float(input('informe a medida do lado do quadrado:'))
informe a medida do lado do quadrado:8
>>> area = lado*lado
>>> dobro = lado*2
>>> print('A area do quadrado é:',area)
A area do quadrado é: 64.0
>>> print('O dobro dessa area é:',dobro)
O dobro dessa area é: 16.0
>>> salario = float(input('valor por hora:'))
valor por hora:8.70
>>> mes = 200
>>> salario = 200*8.70
>>> 
>>> horas = float(input('valor por hora:'))
valor por hora:8.70
>>> mes = float(input('quantas horas por mês:'))
quantas horas por mês:250
>>> salario = horas*mes
>>> print('O seu salario este mês é: R$',salario)
O seu salario este mês é: R$ 2175.0
