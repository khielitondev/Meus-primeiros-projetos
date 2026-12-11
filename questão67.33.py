while True:
    n = int(input('Qual valor da tabuada você quer consultar? '))
    if n<0:
        break
    else:
        print('Se quiser continuar, basta digitar outro número')
    print('-'*30)
    for c in range(1,11):
        print('{}x{}={}'.format(n,c,n*c))
    print('-'*30)
print('PROGRAMA ENCERRADO.VOLTE SEMPRE')