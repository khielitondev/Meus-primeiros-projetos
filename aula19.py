'''pessoas = {'Nome':'Khieliton','sexo':'M','idade':20}'''
'''pessoas['peso']= '100'''
'''print(f' {pessoas ["Nome"]} tem {pessoas["idade"]} anos')'''
'''print(pessoas.values())'''
'''print(pessoas.keys())'''
'''print(pessoas.items())'''
'''for k in pessoas.values():
    print(k)'''
'''for k, v in pessoas.items():
    print(f'{k} = {v}')'''
'''brasil = []
estado = {'uf':'Rio de janeiro','sigla':'RJ'}
estado2 = {'uf':'São paulo','sigla':'SP'}
brasil.append(estado)
brasil.append(estado2)
print(estado)'''
estados = dict()
brasil = list()
for c in range(0,3):
    estados['uf'] = str( input('Unidade federativa:'))
    estados['sigla'] = str( input('Sigla do estado:'))
    brasil.append(estados.copy())
for e in brasil:
    for v in e.values():
        print(v,end=' ')