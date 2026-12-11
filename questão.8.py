x = int(input('Digite o valor para x: '))
termo = 0
for i in range(1,101):
    termo +=(x+i)
print(f'A soma de todos esses termos é igual {termo}')