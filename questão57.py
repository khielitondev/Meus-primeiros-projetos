sexo = str(input('Digite seu sexo [M/F]:')).upper()
while sexo!='M' and sexo!='F':
     print('ERRO! Digite de novo')
     sexo = input('Digite seu sexo [M/F]:').upper()
print('Sexo valido')