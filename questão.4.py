from time import sleep
soma = 0
for c in range(1,1001):
    par = 2*c
    sleep(1)
    soma+=par
    print(soma)
