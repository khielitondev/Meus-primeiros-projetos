funcionarios = []
salarios = []
continuar = 0
while continuar==0:
    funcionario = str(input('Digite o nome do funcionario: '))
    funcionarios.append(funcionario)
    salario = float(input('Informe qual é o seu salario: '))
    salarios.append(salario)
    continuar = int(input('Deseja cadastrar mais alguém? [Digite 0 para sim e digite  1 para não]'))
for i in range(len(funcionarios)):
    if salarios[i]>=2000:
        print(f'{funcionarios[i]} tem o salario maior que 2000')
    else:
        print(f'{funcionarios[i]} tem salario abaixo de 2000')
print(funcionarios,salarios)
ordem = salarios.copy()
ordem.sort()
posição = salarios.index(ordem[-3])
funcionario = funcionarios[posição]
print(f'{funcionario} tem o terceiro maior salario ',salarios[posição])