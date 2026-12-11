ficha = []
while True:
   nome = str(input('Digite seu nome: '))
   nota1 = float(input('Primeira nota: '))
   nota2 = float(input('Segunda nota: '))
   media = (nota1+nota2)/2
   ficha.append([nome,[nota1,nota2],media])
   resp = str(input('Deseja continuar? [S/N]'))
   if resp not in 'Ss':
      break
print('-='*30)
print(f'{"NO.":<4}{"NOME":<10}{"MEDIA":>8}')
print('-'*26)
for i,a in enumerate(ficha):
    print(f'{i:<4}{a[0]:<10}{a[2]:>8.1f}')   
while True:
   print('-'*35) 
   opc = int(input('Mostrar a nota de qual aluno? [Digite 999 para interroper]'))
   if opc==999:
      break
   if opc <= len(ficha) -1:
      print(f'Notas de {ficha[opc][0]} são {ficha[opc][1]}')