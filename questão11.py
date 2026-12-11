n = int(input('Digite os n termos para somar: '))
soma = 0 
denominador = 1
for i in range(1,n+1):
    termo = i/denominador
    soma+=termo
    denominador+=2
print(f'A soma dos n termos é {soma:.2f}')

