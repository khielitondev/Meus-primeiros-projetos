from time import sleep
for i in range(1,5):
    n = int(input('Digite um número para consultar a tabuada:'))
    for c in range(1,11):
        print('{}x{} = {}'.format(n,c,n*c))
        sleep(1)