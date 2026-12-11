galera = list()
pessoa = dict()
soma = media = 0
while True:
    pessoa.clear()
    pessoa['nome'] = str(input('Digite seu nome: '))
    while True:
        pessoa['sexo'] = str(input('Digite seu sexo: [M/F]')).upper()[0]
        if pessoa['sexo'] in 'MF':
          break
        print('ERRO!! Digite M ou F para o sexo')
    pessoa['idade'] = int(input('Digite sua idade: '))
    soma+=pessoa['idade']
    galera.append(pessoa.copy())
    while True:
        resp = str(input('Deseja continuar? [S/N]')).upper()[0]
        if resp in 'SN':
            break
        print('ERRO!!! Responda apenas S ou N')
    if resp =='N':
            break
print('-='*30)
print(f'Ao todo minha lista tem {len(galera)} pessoas')
media = soma/len(galera)
print(f'A media do grupo é {media:5.2f}')
print('As mulheres cadastradas foram',end='')
for p in galera:
    if p['sexo'] in 'Ff':
       print(f'{p["nome"]} ',end='')
print()


  