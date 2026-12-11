
codigo = int(input('digite o número do empregado: (0 para sair do programa) '))
meses = int(input('Digite seu tempo de serviço: '))
maior = meses
pn1 = codigo
menor = meses
pn2 = codigo
while codigo!=0 or meses!=0:
    if meses>maior:
        maior = meses
        pn1 = codigo
    elif meses<maior:
        menor = meses
        pn2 = codigo
    codigo = int(input('Digite o número do empregado: (0 para sair do programa)'))
    meses = int(input('Digite seu tempo de serviço: '))
print(f'O funcionario com maior tempo de serviço é {pn1} com respectivamente {maior} dias')
print(f'O funcionario com um tempo menor de serviço é {pn2} com respectivamente {menor}')
