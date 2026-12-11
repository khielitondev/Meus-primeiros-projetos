cidades = []
temperaturas = []
continuar = 0
while continuar==0:
    cidade = str(input('Digite o nome da cidade: '))
    cidades.append(cidade)
    temperatura = float(input('informe qual é a temperatura de hoje: '))
    temperaturas.append(temperatura)
    continuar = int(input('Deseja adicionar mais alguma coisa? [0 para sim e não para 1]'))
for i in range(len(cidades)):
    if temperaturas[i]>=30:
      print(f'{cidades[i]} tem temperatura acima de 30 graus')
    else:
       print(f'{cidades[i]} tem temperatura abaixo de 30')
print(cidades,temperaturas)
ordem = temperaturas.copy()
ordem.sort()
posição = temperaturas.index(ordem[-2])
cidade = cidades[posição]
print(f'{cidade}, tem a segunda temperatura mais alta',temperaturas[posição])