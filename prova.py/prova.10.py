print('-='*20)
print('     HIDROELETRICA DO KHIELITON')
print('-='*20)
media_kws = []
residencias = []
divisao = 1
soma = 0
continuar = 0
while continuar==0:
    consumo = float(input('Informe seu consumo em KWS: '))
    soma+=consumo
    divisao+=1
    media_kws.append(consumo)
    residencia = str(input('Digite o seu endereço: '))
    residencias.append(residencia)
    continuar = int(input('Deseja cadastrar mais alguma informação? [Digite 0 para sim e 1 para não]'))
for i in range(len(residencias)):
    if media_kws[i]>200:
        print(f'{residencias[i]} tem um redimento maior de 200KWS' )
    else:
        print(f'{residencias[i]} tem um redimento menor que 200KWS')
print(residencias,media_kws)
ordem = media_kws.copy()
ordem.sort()
posicao = media_kws.index(ordem[-2])
residencia = residencias[posicao]
valor = soma/divisao
print(f'O consumo total de todas cidades é {soma}')
print(f'A media do consumo de todas as cidades é {valor}')
print(f'{residencia}, tem o segundo maior registro de consumo',media_kws[posicao])