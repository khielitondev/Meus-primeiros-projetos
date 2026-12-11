altura = float(input('Digite sua altura :'))
peso = float(input('Digite seu peso:'))
imc = peso/altura**2
print('O seu peso é {} então o seu imc é {:.2f}'.format(peso,imc))
if imc>=40:
    print('OBSEDIDADE GRAU 3')
elif 35<=imc<=39>9:
    print('OBESIDADE GRAU 2')
elif 30<=imc<=34.9:
    print('OBESIDADE DE GRAU 1')
elif 25<=imc<=29.9:
    print('SOBREPESO')
elif 18.5<=imc<=24.9:
    print('PESO ADEQUADO')
elif imc<18.5:
    print('BAIXO PESO')
else:
    print('invalido')