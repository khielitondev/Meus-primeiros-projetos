n1 = int(input('Digite o primeiro valor:'))
n2 = int(input('Digite o segundo valor:'))
if n1>n2:
    maior = n1
    menor =n2
    print('O maior valor é {} e o menor valor é {} '.format(maior,menor))
elif n1<n2:
    maior = n2
    menor = n1
    print('O maior valor é {} e o menor é {}'.format(maior,menor))
else:
    print('Não existe valor maior, os dois são iguais')
    