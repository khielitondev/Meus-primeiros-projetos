velocidade = float(input('Digite a velocidade que você está:'))
if velocidade>80:
    print('MULTADO!! Você foi multado')
    multa = (velocidade-80)*7
    print('Já que você ultrapassou o limite, vai ter que pegar uma multa de {:.2f}'.format(multa))
else:
    print('Tenha um bom dia! Dirija com cuidado')