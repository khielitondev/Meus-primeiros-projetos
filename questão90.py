pessoas = {'nome':'Khieliton','Media':'0','situação':'aprovado'}
valor = str(input('Digite seu nome: '))
pessoas['nome'] = valor
media1 = int(input('Digite a primeira nota: '))
media2 = int(input('Digite a segunda nota: '))
soma = (media1+media2)/2
pessoas['Media'] = soma
print(f'A media de {pessoas["nome"]}: {soma}')
print(f'Nome é igual {pessoas["nome"]}')
print(f'A media é igual {soma}')
if soma<7:
    pessoas['situação'] = 'Reprovado'
else:
    pessoas['situação']= 'Aprovado'
print(pessoas)
