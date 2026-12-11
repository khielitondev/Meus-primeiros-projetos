def area(larg,comp):
    a = larg*comp
    print(f'a area de um terreno de dimesão {larg} X {comp} = {a:.2f}m²')



print('-----CONTROLE DE TERRENO-----')
l = float(input('Largura: '))
c = float(input('comprimento '))
area(l,c)