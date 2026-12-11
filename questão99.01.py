from time import sleep
def maior(*num):
    soma = maior = 0
    print('-='*30)
    print('\n anaisando valores passados')
    for valor in num:
        print(f'{valor} ', end='',flush=True)
        sleep(0.3)
        if soma==0:
            maior=valor
        else:
            if valor>maior:
                maior = valor

        soma+=1
    print(f'Foram informados {soma} valores ')
    print(f'E o maior número é {maior}')



maior(9,5,4,6,2,1)
maior(3,4,1,2)
maior(1,5,7,9)
maior(2,4,6)