print('-='*20)
print('      POLICIAL FEDERAL KHIELITON')
print('      A POSTOS!!!')
print('-='*20)
veiculos = []
velocidades = []
continuar = 0
while  continuar==0:
    veiculo = input('Digite o nome do carro: ')
    veiculos.append(veiculo)
    velocidade = float(input('Digite a velocidade do veiculo: [Em KM]'))
    velocidades.append(velocidade)
    continuar = int(input('Deseja acrescentar mais alguma coisa? [Digite 0 para sim e 1 para não]'))
for i in range(len(veiculos)):
    if velocidades[i]>=80:
        print(f'{veiculos[i]} Registrou uma velocidade acima de 80KM/H')
    else:
        print(f'{veiculos[i]} Registou uma velocidade abaixo dos 80KM/H')
print(veiculos,velocidades)
ordem = velocidades.copy()
ordem.sort()
posição = velocidades.index(ordem[-2])
veiculo = veiculos[posição]
print(f'{veiculo}, tem a segunda maior velocidade registrada',velocidades[posição])