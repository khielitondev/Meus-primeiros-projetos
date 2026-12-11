matriz = []
for i in range( 3):
    linha = []
    for j in range(3):
        numero = int(input(f'Digite o número [{i}, {j}]: '))
        linha.append(numero)
    matriz.append(linha)
    for linha in matriz:
        print(linha)