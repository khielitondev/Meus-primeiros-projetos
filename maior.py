p1 = float(input('digite o primeiro número:'))
p2 = float(input('digite o segundo número:'))
p3 = float(input('digite o terceiro número:'))
menor = p1
if p2 < menor:
     menor = p2
if p3 < menor:
     menor = p3
print(f'você deve comprar o produto que custa: R$ {menor}')
    
    
