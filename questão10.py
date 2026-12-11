x = float(input('Digite o valor em radianos : '))
soma = 0
sinal = -1
expoente = 3
denominador = 3
for i in range(2,51):
    termo = (x**expoente)/denominador
    soma +=sinal*termo
    expoente+=2
    denominador+=2
    sinal*= -1
print(f'A aproximação do arco tangente  de {x} para 50 termo é {soma:.3f}: ')
