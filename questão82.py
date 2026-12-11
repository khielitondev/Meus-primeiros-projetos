valores = []
pares = []
impares = []
while True:
    n = int(input('Digite um valor: '))
    valores.append(n)
    if n%2==0:
        pares.append(n)
    else:
        impares.append(n)
    resp = str(input('Deseja continuar? [S/N]: '))
    if resp not in 'Ss':
        break
print(f'Todos os valores encontrados foram {valores}')
print('-='*30)
print(f'Os valores pares digitados foram {pares}')
print('-='*30)
print(f'Os valores impares digitados foram {impares}')
