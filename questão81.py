lista = []
cont = 0
while True:
    d = int(input('Digite um valor: '))
    lista.append(d)
    cont+=1


    resp = str((input('Deseja continuar? [S/N]: ')))
    if resp not in 'Ss':
        break
lista.sort(reverse=True)
if 5 in lista:
    print('Então o 5 faz parte da lista')
else:
    print('Então o 5 não faz parte da lista')
print(f'A quantidade de elementos digitados foram {cont}')
print(lista)
print(f'No conjunto dos elementos tem a presença do cinco e ele está na posição {lista.index(5)+1}')
