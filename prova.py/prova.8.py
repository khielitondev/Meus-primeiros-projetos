from time import sleep
print('-='*20)
print('      MERCADINHO DO KHIELITON')
print('-='*20)

produtos = []
quantidades = []

continuar = 0

while continuar==0:
    produto = str(input('Digite o nome do produto: '))
    produtos.append(produto)
    quantidade = int(input('Digite quantas unidades tem desse produto no estoque:'))
    quantidades.append(quantidade)
    continuar = int(input('Deseja registrar mais alguma coisa? [Digite 0 para sim e 1 para não]'))

for i in range(len(produtos)):
    if quantidades[i]>10:
        print(f'{produtos[i]} tem mais de 10 unidades')
        sleep(1.0)
    else:
        print(f'{produtos[i]} tem menos de 10 unidades')
        sleep(1.0)
print(produtos,quantidades)

ordem = quantidades.copy()
ordem.sort()
posição = quantidades.index(ordem[-2])
ponto = quantidades.index(ordem[0])

produto = produtos[posição]
valor = produtos[ponto]

print(f'{produto}, tem o segundo maior valor',quantidades[posição])
print(f'{valor}, tem a menor quantidade no estoque',quantidades[ponto])
