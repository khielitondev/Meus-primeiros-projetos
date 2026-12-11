n1 = float(input('Digite a sua primeira nota:'))
n2 = float(input('Digite a sua segunda nota:'))
media = (n1+n2)/2
if media>=7:
    print('APROVADO')
elif 5<media<6.9:
    print('RECUPERAÇÂO')
elif media<=5:
    print('REPROVADO')
else:
    print('Nota invalida')