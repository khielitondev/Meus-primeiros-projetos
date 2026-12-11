alturas = []
nomes = []
continuar = 0
while continuar==0:
    altura = float(input('Digite sua altura: '))
    alturas.append(altura)
    nome = str(input('Digite seu nome: '))
    nomes.append(nome)
    continuar = int(input('Se quiser adicionar mais (Digite 0 para sim e 1 para não: )'))
for i in range(len(alturas)):
    if alturas[i]>=1.7:
         print(f'{nomes[i]} é alto')
    else:
         print(f'{nomes[i]} é baixo')
print(nomes, alturas)
ordem = alturas.copy()
ordem.sort()
posicao = alturas.index(ordem[-2])
nome = nomes[posicao]
print(f' {nome}, tem a segunda altura mais alta',alturas[posicao])