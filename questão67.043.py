while True:
    n = int(input('Qual valor você desejar consultar na tabuada? '))
    for c in range(1,11):
        print('{}x{}={}'.format(n,c,n*c))
    if n<0:
        break
    else:
        print('Se quiser continuar digite outro número ')
print('Fim do pograma')