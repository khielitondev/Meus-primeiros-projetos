
idade = list()
pessoas = list()
sexo = list()
dados = dict(pessoas,idade,sexo)

while True:
    pessoas.append(str(input('Digite seu nome: ')))
    idade.append(int(input('Digite sua idade: ')))
    sexo.append(str(input('Digite seu sexo? [F/M]:')))
    resp = str(input('Deseja continuar? [S/M]:'))
    if resp not in 'Ss':
        break
print(dados)
print(f'O grupo contem {len(pessoas)} membros')
soma = sum(idade)/len(idade)
print(f'A media da idade do grupo é {soma:.2f}')