numero = int(input('Digite o primeiro número:'))
maior = numero
menor = numero
for i in range(9):
    numero = int(input((f'o numero{i+2}:')))
    if numero > maior:
        maior = numero
        print('Esse é o maior número')
    elif numero < menor:
        menor = numero

    print('Esse é o maior número:',maior)
    print('Esse foi o menor número:',menor)
            