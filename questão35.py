l1 = float(input('Digite o primeiro segmento:'))
l2 = float(input('Digite o segundo segmento:'))
l3 = float(input('Digite o terceiro segmento:'))
if l1+l2>l3 and l2+l3>l1 and l1+l3>l2:
    print('Os segmentos acima podem formar um triângulo')
    if l1==l2 and l1==l3 and l2==l3:
     print('Então é um triângulo equilatero')
    elif l1==l2 and l1!=l3 and l2!=l3:
       print('Então o triângulo é isoceles')
    elif l1!=l2 and l1!=l3 and l2!=l3:
     print('Então todos lados são diferentes e é um triângulo escaleno')
else:
   print('Os segmentos acima não podem formar um triângulo')
    
