n = s=0
while True:
    n = int(input('Digite um número:'))
    if n==999:
        break
    s+=n
print('Fim do programa e o resultado da soma é {}'.format(s))