contador = 0
p1 = input('Telefonou para vítima?').lower().strip()
if p1=='sim'or p1=='s':
    contador = contador+1
p2 = input('esteve no local do crime?').lower().strip()
if p2=='sim'or p2=='s':
    contador = contador+1
p3 = input('Mora perto da vítima?').lower().strip()
if p3=='sim' or p3=='s':
    contador = contador+1
p4 = input('devia pra vítima?').lower().strip()
if p4=='sim'or p4=='s':
    contador = contador+1
p5 = input('Já trabalhou com a vítima?').lower().strip()
if p5=='sim'or p5=='s':
    print('/n---veredito---')
if contador==5:
    print('É o assasino')
elif contador>=3:
    print('Cumplice')
elif contador==2:
    print('Suspeito')
else:
    print('Inocente')