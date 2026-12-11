totdehomem =0
totdemulher = 0
pessoascom18 = 0
resp = 'S'
sexo=''
while resp in 'Ss':
    while sexo not in 'MF':
       nome = str(input('Digite seu nome:'))
       idade = int(input('Digite sua idade:'))
       sexo = str(input('Qual é o seu sexo? [M/F]')).upper().strip()
       resp = str(input('Deseja continuar ? [S/N]'))
       if sexo in 'Mm':
         totdehomem+=1
       if sexo in 'fF' and idade<20:
         totdemulher+=1
       if idade<18:
         pessoascom18+=1
       else:
        print('Erro')
print('O total de homens é {}'.format(totdehomem))
print('O total de mulheres abaixo dos 20 anos é {}'.format(totdemulher))
print('O grupo de pessoas que tem menos de 18 é {}'.format(pessoascom18))
