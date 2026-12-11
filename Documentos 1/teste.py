tothomem=0   
totmulher=0
for i in range(1,11):
    sex = str(input('Digite seu sexo: [M/F]')).upper()
    if sex in 'Mm':
        tothomem+=1
    else:
        totmulher+=1
print(f'A quantidade de homens é {tothomem}')
print(f'A quantidade de mulheres é {totmulher}')
