numero = ('zero','um','dois','três','quatro','cinco','seis','sete','oito','nove','dez','onze','doze','treze','quatoze'
          'quinze','dezesseis','dezessete','dezeoito','dezenove','vinte')
while True:
   escolha = int(input('Escolha um número de 0 a 20: '))
   if 0<=escolha<=20:
       break
   print('Tente novamente.',end='')
print(f'Você digitou {numero[escolha]}')