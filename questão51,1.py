primeiro = int(input('Primeiro termo:'))
razão = int(input('Razão:'))
vigessimo = primeiro+(20-1)*razão
for c in range(primeiro,vigessimo+razão,razão):
    print('{}'.format(c), end= ' → ')
print('ACABOU')