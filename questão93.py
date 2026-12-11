jogos = dict()
jogos['nome'] = str(input('Digite o nome do jogador: '))
partidas = list()
tot = int(input(f'Quantos partidas {jogos['nome']} jogou:? '))
for c in range(0,tot):
    partidas.append(int(input(f'Quantos gols o jogador fez na partida {c}:')))
jogos['gols']= partidas[:]
jogos['total'] = sum(partidas)
print('-='*30)
print(jogos)
print('-='*30)
for k,v in jogos.items():
    print(f'O campo tem {k} tem o valor de {v}')
print('-='*30)
print(f'O {jogos["nome"]} jogou {len(jogos["gols"])} partidas')
for i,v in enumerate(jogos['gols']):
    print(f' =>  Na partida {i}, fez {v} gols')
print(f'O total de gols foi {jogos["total"]}')