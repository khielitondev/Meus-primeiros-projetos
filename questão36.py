casa = int(input('Qual é o valor da casa que você quer comprar?'))
salario = float(input('Quanto é o seu salario?'))
anos = int(input('Em quantos anos você planeja pagar ?'))
meses = anos*12
valor = casa/meses
mensal = salario*30/100
print('O valor total é {:.2f}'.format(valor))
if mensal>=valor:
    print('Então o emprestivo está aprovado')
elif mensal<valor:
    print('O emprestimo foi negado')
else:
    print('Valor suspenso ')
print('O valor da casa é {} e o valor minimo é {} e o valor das prestações ficou por {:.2f}'.format(casa,mensal,valor))