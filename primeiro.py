nome = str(input('Digite uma frase :')).upper().strip()
print('Quantas letra A aparecem em {}'.format(nome.count('A')))
print('A primeira letra a apareceu na posição {}'.format(nome.find('A')+1))
print('A ultima letra a apareceu na posição {}'.format(nome.rfind('A')+1))
