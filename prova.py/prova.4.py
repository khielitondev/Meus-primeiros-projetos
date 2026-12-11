alunos = []
notas = []
continuar = 0
while continuar==0:
    aluno = str(input('Digite o nome do aluno: '))
    alunos.append(aluno)
    nota = float(input('Digite a media final: '))
    notas.append(nota)
    continuar = int(input('Deseja adicionar mais alunos? [Digite 0 para sim e 1 para não]'))
for i in range(len(alunos)):
    if notas[i]>=7:
        print(f'{alunos[i]} estão aprovados')
    else:
        print(f'{alunos[i]} Reprovados')
print(alunos,notas)
ordem = notas.copy()
ordem.sort()
posição = notas.index(ordem[-2])
aluno = aluno[posição]
print(f'{aluno}, tem a segunda maior nota',notas[posição])