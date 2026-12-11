soma = 0
media = 0
maior = 0
nomevelho = 0
totmulher20 = 0
for p in range(1,5):
    print('------{}------ PESSOAS'.format(p))
    nome = str(input('Digite o seu nome:')).strip()
    idade = int(input('Digite sua idade:'))
    sex = str(input('Digite seu sexo[M/F]:')).strip()
    if p==1 and sex in 'Mm':
        maior=idade
        nomevelho=nome
    if sex in 'Mm'and idade>maior:
        maior = idade
        nomevelho = nome
    if sex in 'Ff' and idade<20:
        totmulher20+=1
    soma+=idade
media = soma/4
print('A media das idades do grupo é {}'.format(media))
print('O homem mais velho do grupo tem {} anos e o seu nome é {}'.format(maior,nome))
print('A quantidade de mulheres abaixo dos 20 é {}'.format(totmulher20))