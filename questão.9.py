soma = 0
numerador = 1000
for i in range(1,51):
    termo = numerador/i
    soma+=termo
    numerador-=3
print(f'A soma dos 50 primeiros número {soma:.4f} ')