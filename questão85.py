conjunto = []
valores = []
pares = []
impares = []
for p in range(1,8):
    valores.append(int(input(f'Digite o {p} valor: ')))
for i,v in enumerate(valores):
    if v%2==0:
        pares.append(v)
        pares.sort()
    elif v%2==1:
        impares.append(v)
        impares.sort
print(f'Os numeros pares são {pares}')
print(f'Os números impares são {impares}')