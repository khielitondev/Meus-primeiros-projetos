print('-='*30)
print('-------LANCHONENTE DO KHIELITON-------')
print('-='*30)
#tuplas são imutaveis
lanche = ['hamburguer','pizza','suco','refrigerante','pudim']
print(sorted(lanche))
#for cont in range(0,len(lanche)):
    #print(lanche[cont])

for pos,comida in enumerate(lanche):
    print(f'Eu vou comer {comida} na posiçao {pos}')