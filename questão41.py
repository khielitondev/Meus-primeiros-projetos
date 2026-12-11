from datetime import datetime
ano = int(input('Digite o ano que você nasceu:'))
valor = datetime.now().year
idade = valor-ano
categoria = idade
print('Se você nasceu no ano {} então você tem {}'.format(ano,categoria))
if categoria>20:
    print('CATEGORIA MASTER')
elif categoria ==20:
    print('CATEGORIA SENIOR')
elif 15<=categoria<=19:
    print('CATEGORIA JUNIOR')
elif 10<=categoria<=14:
    print('CATEGORIA INFATIL')
elif 1<=categoria<=9:
    print('CATEGORIA MIRIM')
else:
    print('Categoria inexistente para essa faixetaria')