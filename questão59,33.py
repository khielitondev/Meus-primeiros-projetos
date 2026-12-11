n1 = int(input('Digite o primeiro valor:'))
n2 = int(input('Digite o segundo valor:'))
opção = 0
while opção!=5:
   print('''  [1] Soma
         [2] Multiplicar
         [3] Maior
         [4] Novos valores
         [5] Sair''')
   opção = int(input('Digite a sua opção:'))
   if opção==1:
      soma = n1+n2
      print('a soma entre os números {} e {} é igual {}'.format(n1,n2,soma))
   elif opção==2:
      multiplicar = n1*n2
      print('A multiplicaçã do {} pelo {} é {}'.format(n1,n2,multiplicar))
   elif opção==3:
      if n1>n2:
        maior = n1
      else:
         maior = n2
         print('O maior número é {}'.format(maior))
   elif opção==4:
      print('Digite novos números')
      n1 = int(input('Digite o primeiro número:'))
      n2 = int(input('Digite o segundo número:'))
   elif opção==5:
      print('Fim do programa. Volte sempre')

      

     
   