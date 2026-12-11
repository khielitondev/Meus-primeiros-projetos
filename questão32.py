from datetime import date
ano = int(input('O ano que você quer analizar? coloque 0 para o ano atual:'))
if ano==0:
  ano = date.today().year
if ano%4 == 0 and ano % 100!= 0 and ano%400 !=0:
    print('Então o ano {} é bissexto'.format(ano))
else:
    print('Então o ano {} NÃO é bissexto'.format(ano))