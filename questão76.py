listagem = ('Lápis',1.75, 
            'Borracha',2,
            'caderno',15.90,
            'Estojo',25,
            'transferidor',4.20,
            'compasso',9.90,
            'mochila',120.32,
            'canetas',22.50,
            'livro',34.90,)
print('_'*30)
print('LISTAGEM DE PREÇOS')
print('_'*30)
for pos in range(0,len(listagem)):
    if pos%2==0:
     print(f'{listagem[pos]:.<30}',end='')
    else:
     print(f'R${listagem[pos]:>7}')
