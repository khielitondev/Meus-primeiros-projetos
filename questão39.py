from datetime import datetime
ano = int(input('Digite o ano que você nasceu:')) 
valor = datetime.now().year
idade = valor-ano
print('Você nasceu em {} então você tem {}'.format(ano,idade))
if idade ==18:
    print('Deve se alistar imediatamente')
elif idade >18:
    print('Então você precisa fazer o mais rápido possível')
elif idade<18:
    print('Então você ainda tem muito tempo para se alistar')
else:
    print('Indefinido')