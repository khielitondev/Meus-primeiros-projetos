n = int(input('Quantos quadrilateros você deseja calcular??: '))
for c in range(n):
    l1 = float(input('Digite o tamanho do lado 1:  '))
    l2 = float(input('Digite o tamanho do lado 2: '))
    area = l1*l2
    print(f'O {n} quadrilatero tem o valor de area {area:.2f}')
