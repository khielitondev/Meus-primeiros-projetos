numeros = list()
while True:
    n = int(input('Digite um valor: '))
    if n not in numeros:
        numeros.append(n)
        print('Valor adicionado...')
    else:
        print('Valor duplicado! Não vou adicionar....')
    r = str(input('Deseja adicionar mais algum número? [S/N]'))
    if r in 'Ss':
        n = int(input('Digite um valor: '))
    else:
        break
print(numeros)