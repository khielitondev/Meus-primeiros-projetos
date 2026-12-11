from datetime import date
cadastro = {'Nome':'Khielito','idade':'20','ctps':'1203','ano':'2000','salario':'1000'}
n = str(input('Digite seu nome: '))
cadastro['Nome'] = n
atual = date.today().year
ano = int(input('Digite o ano do seu nascimento: '))
idade = atual-ano
cadastro['idade'] = idade
cpts = int(input('Carteira de trabalho [Digite 0 caso não tenha]: '))
cadastro['ctps'] = cpts
contratação = int(input('Digite o ano que você foi contratado: '))
cadastro['ano'] = contratação
renda = float(input('Digite seu salário: '))
cadastro['salario'] = renda
tempo = atual-contratação
falta = 35-tempo
aposentadoria = idade+falta
print('-='*25)
print(cadastro)
print(f'Nome tem valor de {n}')
print(f'Idade tem valor {idade}')
print(f'cpts tem valor de {cpts}')
print(f'Contratação tem valor de {contratação}')
print(f'O salario tem valor de {renda}')
print(f'Aposentadoria tem valor de {aposentadoria}')


