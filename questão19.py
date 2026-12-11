resp = 's'
temperatura = float(input('Digite a temperatura: '))
maior = temperatura
menor = temperatura
while resp =='s':
    resp = str(input('Deseja registrar mais alguma temperatura? : '))
    if resp=='s':
        temperatura = float(input('Digite a temperatura'))
    if temperatura> maior:
        maior = temperatura
        menor = temperatura
    elif temperatura<menor:
        menor = temperatura
print(maior)
print(menor)