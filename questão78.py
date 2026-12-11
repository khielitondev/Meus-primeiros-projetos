valores = list()
for cont in range(0,5):
    valores.append(int(input('Digite um valor para posição {}: '.format(cont))))
print(valores)

     
for c,v in enumerate(valores):
    print(f'na posição {c} encontrei o valor {v}')
print('-='*30)
print(f'O maior valor encontrado foi {max(valores)}')
print(f'O menor valor encontrado foi {min(valores)}')
