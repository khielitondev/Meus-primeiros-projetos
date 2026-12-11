resp ='s'
valor = 0
soma=0
while resp =='s':
   pessoa = int(input('Digite a sua idade: '))
   soma+=pessoa
   valor+=1
   resp = input('Deseja adicionar mais pessoas?: ').lower()

   
if valor>0:
   divisão = soma/valor
   if divisão<=25:
      print(f'Essa turma {divisão} é jovem')
   elif divisão<=60:
      print(f'Essa turmam {divisão} é adulta')
   elif divisão>60:
      print(f'Essa turma {divisão} é idosa ')
 