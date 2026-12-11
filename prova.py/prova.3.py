print('-='*20)
print('         DEPOSiTO DO KHIELITON')
print('-='*20)
produtos = []
precos = []
continuar = 0
while continuar==0:
    produto = str(input('Informe qual produto você desejar adicionar: '))
    produtos.append(produto)
    preco = float(input('Qual é o preço do produto para colocar no registro? '))
    precos.append(preco)
    continuar = int(input('Deseja adicionar mais alguma coisa? [Digite 0 para sim e 1 para não]'))
print(produtos, precos)
for i in range(len(produtos)):
    if precos[i]>=100:
        print(f'  {produtos[i]} tem valor de 100 reais ou acima')
    else:
        print(f' {produtos[i]} tem valor abaixo de 100 reais')
print(produtos,precos)
ordem = precos.copy()
ordem.sort()
posição = precos.index(ordem[-2])
produto = produtos[posição]
print(f'{produto}, tem o segundo maior valor encontrado',precos[posição])