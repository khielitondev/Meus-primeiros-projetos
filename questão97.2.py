def area(larg,comp):
    a = larg*comp
    print(f'A área de terreno {larg}X{comp} é de {a:.2f}m².')



print('CONTROLE DE TERRENO')
print('-'*20)
l = float(input('Largura(m): '))
c = float(input('Comprimento(m): '))
area(l,c)