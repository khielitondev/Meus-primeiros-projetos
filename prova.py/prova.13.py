print('-='*20)
print('    OLIMPIADAS DO KHIELITON')
print('-='*20)
participantes = []
pontuacaos = []
continuar = 0
while continuar==0:
    participante = str(input('Informe o nome do participante: '))
    participantes.append(participante)
    pontuacao = int(input('Informe a sua pontuação: '))
    pontuacaos.append(pontuacao)
    continuar = int(input('Digite 0 para sim e 1 para não'))
for i in range(len(participantes)):
    if pontuacao>70:
        print(f'{participantes[i]}, tem uma pontuacao maior de 70')
    else:
        print(f'{participantes[i]}, Tem uma pontuação menor de 70')
print(participantes,pontuacao)
ordem = pontuacaos.copy()
ordem.sort()
posicao = pontuacaos.index(ordem[-2])
participante = participantes[posicao]
lista = pontuacaos.index(ordem[-1])
pessoa = participantes[lista]
print(f'{participante}, tem a segunda maior pontuação',pontuacaos[posicao])
print(f'{pessoa}, tem a maior pontuação',pontuacaos[lista])
