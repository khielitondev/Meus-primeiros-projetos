print('-------INTERROGATORIO POLICIAL-------')
print('Responda apenas com sim ou não')

resposta = 0

p1 = input('Telefonou para vitíma? ').lower().strip()
if p1=='sim' or p1=='s':
   print('Informação guardada')
   if p1!='sim' or p1!='s':
        print('ERRO!!! Digite de novo')
        p1= input('Telefonou para vitíma? ').lower().strip()

