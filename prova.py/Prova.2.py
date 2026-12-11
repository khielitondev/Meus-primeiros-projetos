elementos = []
ponto_fusao = []
continuar = 0
while continuar==0:
    elemento = str(input('Digite o nome do elemento [EX: MG(MAGNESIO)]: '))
    elementos.append(elemento)
    fusao = float(input('Digite a temperatura que ocorre o ponto de fusão: '))
    ponto_fusao.append(fusao)
    continuar = int(input('Se quiser adicionar mais (Digite 0 para sim e 1 para): '))
for i in range(len(elementos)):
    if ponto_fusao[i]>=25:
        print(f'{elementos[i]} Ele não altera o estado')
    else:
        print(f'{elementos[i]} Ele altera o estado')
print(elementos,ponto_fusao)
lista_organizada = ponto_fusao.copy()
lista_organizada.sort()
posicao = ponto_fusao.index(lista_organizada[-2])
elemento = elementos[posicao]
print(f'{elemento}, tem a segunda maior temperatura de ponto de fusão',ponto_fusao[posicao])