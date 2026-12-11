idade =int(input('Digite a idade do nadador:'))
if idade >= 18:
    print('Classificação adulto')
elif idade >=14 :
    print('Classificação juvenil')
elif idade>=11:
    print('Classificação A(juvenil)')
elif idade>=8:
    print('Classificação B(infatil)')
else:
    print('Classificação A(infatil)')