num = list()
pares = []
impares = []
while True:
    num.append(int(input('Digite um valor: ')))
    resp = str(input('Deseja continuar? [S/N]: '))
    if resp not in 'Ss':
        break
for i,v in enumerate(num):
    if v%2==0:
        pares.append(v)
    elif v%2==1:
        impares.append(v)
print('-='*30)
print(f'Todos os valores digitados foram {num}')
print(f'Os numeros pertecentes ao grupo par é {pares}')
print(f'Os números pertecentes ao grupo dos impares são {impares}')
