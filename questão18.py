n = int(input('Digite o valor de n: '))
razão = int(input('Digite o valor da razão: '))
a1 = int(input('Digite o valor do primeiro termo: '))
print(a1,end='')
for i in range(2,n+1):
    termo = a1+(i-1)*razão
    print(f' {termo}',end='')