matriz = [[0,0,0], [0,0,0], [0,0,0]]
spar = maior = slcol = 0
for i in range(0,3):
    for c in range(0,3):
        matriz[i] [c] = int(input(f'Digite os valores para [{i}, {c}]: '))
print('-='*30)
for i in range(0,3):
    for c in range(0,3):
        print(f'[{matriz[i][c]:^5}]',end='')
        if matriz[i][c]%2==0:
            spar+=matriz[i][c]
    print()
print('-='*30)
print(f'A soma dos valores pares é {spar}')
for i in range(0,3):
    slcol +=matriz[i][2]
print(f'A soma dos elementos da terceira coluna é {slcol}')
for c in range(0,3):
    if c==0:
        maior = matriz [1] [c]
    elif matriz [1] [c]>maior:
        maior = matriz [1] [c]
print(f'O maior elemento da linha dois é {maior}')