soma = 0
media = 0
maioridade = 0
nomevelho =0
totmulher = 0
for c in range(1,5):
    print('-----{} PESSOA-----'.format(c))
    nome = str(input('Digite seu nome:')).strip()
    idade = int(input('Digite sua idade:'))
    sexo = str(input('Digite seu sexo [M\F]:')).strip()
    if c==1 and sexo in 'Mm':
        maioridade=idade
        nomevelho = nome
    if sexo in 'Mm' and idade>maioridade:
       maioridade= idade
       nomevelho = nome
    if sexo in 'Ff' and idade<20:
        totmulher+=1
    soma+=idade
media = soma/4
print('A media do grupo é {}'.format(media))
print('A pessoas mais velha é {} e a sua idade é {}'.format(nomevelho,maioridade))
print('Quantidade de mulheres no grupo abaixo dos 20 anos é {}'.format(totmulher))