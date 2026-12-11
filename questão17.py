n = int(input('Digite um valor maior que 3: '))
while n<3:
   n = int(input('Invalido!!! Digite um valor maior que 3: '))
t1 = int(input('Digite o primeito termo: '))
t2 = int(input('Digite o valor do segundo termo: '))
for i in range(3,n+1):
    if i%2==1:
        atual = t1+t2
    else:
        atual= t2-t1
    t1=t2
    t2=atual
    print(f' {atual}',end='')
