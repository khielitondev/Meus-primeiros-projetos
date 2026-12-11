print('-='*30)
print('--------LISTA DO BRASILEIRÂO--------')
print('-='*30)
campeonato = ('Palmeira','Flamengo','fluminense','bragantino','Atletico-PR','bahia','coritiba','São paulo','botafogo'
              ,'EC Vitoria','Atletico-MG','Corinthias','Cruzeiro','Internacional','Santos','Gremio','Vasco da gama','Mirassol',
              'Remo','chapecoense')
print('-='*30)
print('Os 5 primeiros times são {}'.format(campeonato[0:5]))
print('Os 4 últimos times da tabela são {}'.format(campeonato[16:]))
print('A posição que a chapecoense se encontra é na {}'.format(campeonato.index('chapecoense')+1))
print('Em ordem alfabetica fica {}'.format(sorted(campeonato)))