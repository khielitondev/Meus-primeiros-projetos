num = [[], []]
valor = 0
for p in range(1,8):
    valor = int(input(f'Digite o {p}o. valor: '))
    if valor%2==0:
        num[0].append(valor)
    else:
        num[1].append(valor)
print('-='*30)
num[0].sort()
num[1].sort()
print(f'Todos os valores pares {num[0]}')
print(f'Todos os valores impares {num[1]}')