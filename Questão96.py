time = list()
jogador = dict()
partidas = list()
while True:
   jogador.clear()
   jogador['nome'] = str(input('Digite o nome do jogador: '))
   tot = int(input(f'Quantos partidas {jogador['nome']} jogou:? '))
   partidas.clear()
   for c in range(0,tot):
       partidas.append(int(input(f'Quantos gols o jogador fez na partida {c+1}:')))
   jogador['gols']= partidas[:]
   jogador['total'] = sum(partidas)
   time.append(jogador.copy())
   while True:
      resp = str(input('Deseja continuar? [S/N]: ')).upper()[0]
      if resp in 'SN':
        break
      print('ERRO!!! Só pode escolher entre S ou N')
   if resp == 'N':
         break
print('-='*30)
print('cod ',end='')
for i in jogador.keys():
    print(f'{i:<15}',end='')
print()
for k, v in enumerate(time):
    print(f'{k:>3}',end='')
    for d in v.values():
        print(f'{str(d):<15}',end='')
    print()
print('-='*30)
while True:
   busca = int(input('Mostrar dados de qual jogador? [999 para parar]'))
   if busca == 999:
       break
   if busca>=len(time):
       print(f'ERRO!!! Não existe nem um jogador com o códico {busca}')
   else:
      print(f'-----Levatamento do jogador {time[busca] ['nome']}')
      for i, g in enumerate(time[busca] ['gols']):
          print(f'     no jogo {i+1} fez {g} gols')
   print('-='*40)
print('<< VOLTE SEMPRE>>')





'''print('-='*40)
print(f'O {jogador["nome"]} jogou {len(jogador["gols"])} partidas')
for i,v in enumerate(jogador['gols']):
    print(f' =>  Na partida {i}, fez {v} gols')
print(f'O total de gols foi {jogador["total"]}')'''


