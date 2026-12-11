a = str(input('Digite o seu nome completo:'))
print('Analisado seu nome...')
print('Seu nome em maisculo é {} '.format(a.upper()))
print('Seu nome em minusculo é {}'.format(a.lower()))
print('A quantidade de letras que tem seu nom é {}'.format(len(a)-a.count(' ')))
print('Seu primeiro tem {} letras'.format(a.find(' ')))

