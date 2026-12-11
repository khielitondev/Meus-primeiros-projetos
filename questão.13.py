int1 = int(input('Digite um número inteiro: '))
int2 = int(input('Digite um número inteiro: '))
if int1>int2:
  print('Os números nesse espaço são: ',end='')
  for i in range(int1-1,int2,-1):
    print(f'{i} ',end='')

    