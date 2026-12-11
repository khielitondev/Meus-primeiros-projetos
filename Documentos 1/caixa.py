altura = float(input('digite sua altura em metros (ex: 1.72):'))
genero = input('Digite seu genero(M-mulher ou H-homem):').upper().strip()

if genero == 'H':
    calculo = (72.7 * altura) - 58
elif genero == 'M':
    calculo = (62.1 * altura) - 44.7

# REPARA: Totalmente encostado na esquerda para funcionar para os dois!
print('Seu peso ideal é:', calculo)

