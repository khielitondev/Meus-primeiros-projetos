print('-='*30)
campeonato = ('Palmeira','Flamengo','fluminense','bragantino','Atletico-PR','bahia','coritiba','São paulo','botafogo'
              ,'EC Vitoria','Atletico-MG','Corinthias','Cruzeiro','Internacional','Santos','Gremio','Vasco da gama','Mirassol',
              'Remo','chapecoense')
print('LISTA DO BRASILERÂO')
print(campeonato)
print('-='*30)
print('Os cinco primeiros times são {}'.format(campeonato[:5]))
print('-='*30)
print('Os quatros ultimos times são {}:'.format(campeonato[16:]) )
print('-='*30)
print('O time da chapecoense está na posição {}'.format(campeonato.index('chapecoense')+1)) 
print('-='*30)
print(f'Times em ordem alfabetica{sorted(campeonato)}')