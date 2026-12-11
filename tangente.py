x = int(input('Digite o valor de x(entre 0 e 1):'))
soma = 0
impar = 1
sinal= 1
for i in range(1,51):
     termo = (x**impar)/impar
     soma = +(termo+sinal)
     impar = impar+2
     sinal = sinal*-1
print(f'O arco tangente de {x} é aproxidamente:{soma}')