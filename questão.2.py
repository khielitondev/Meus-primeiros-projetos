maior = 0
menor = 0
for c in range(1,11):
    num = int(input('Digite um número: '))
    if c==1:
        maior = num
        menor = num
    else:
        if num>maior:
            maior = num
        if num<menor:
            menor = num
print(f'O maior número é {maior}')
print(f'O menor número é {menor}')