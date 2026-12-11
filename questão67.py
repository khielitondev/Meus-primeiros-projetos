n =0
while True:
    n = int(input('Quer ver a tabuada de qual valor?:'))
    print('-'*30)
    for c in range(1,11):
        print('{}x{}={}'.format(n,c,n*c))
    print('-'*30)
    if n<0:
        break
    else:
        print('Se quiser continuar basta digitar outro número')
print('Fim do programa')