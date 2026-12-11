número = ('zero','um','dois','três','quatro','quinto','seis','sete','oito','nove','dez','onze','doze','treze','quatoze','quize'
          ,'dezesseis','dezessete','dezoito','dezenove','vinte')
while True:
    escolha = int(input('Escolha um número entre 0 a 20: '))
    if 0<=escolha<=20:
        break
    print('Tente novamente ',end='')
print(f'O número que você escolheu foi {número[escolha]}')
