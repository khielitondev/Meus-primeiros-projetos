horas = int(input('Quantas horas por mês vc cumpre:'))
valor = float(input('Valor das horas é:'))
salario = horas*valor
if salario<=900:
    porcentagem = 0
elif salario<=1500:
     porcentagem =5
elif salario<=2500:
    porcentagem = 10
else:
    porcentagem = 20
imposto = salario*(porcentagem/100)
inss = salario*0.10
fgts = salario*0.11
desconto = imposto+inss
liquido = salario-desconto
print('O salario liquido vai ser de:R$',liquido)


      
