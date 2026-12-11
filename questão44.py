valor = float(input('Qual foi o valor da sua compra? '))
modo = str(input(''' A forma de pagamento que você quer é: 
[ 1 ] a vista no dinheiro/cheque
[ 2 ] a vista no cartão
[ 3 ] Dividido em duas parcelas
[ 4 ] Divido em 3 parcelas ou mais:''' ))
if modo =='1':
    conta = valor-(valor*10/100)
    print('A sua compra deu {:.2f} e com o desconto de 10% valor total é {:.2f}'.format(valor,conta))
elif modo =='2':
    final = valor-(valor*5/100)
    print('A sua conta é {:.2f} e com o desconto fica por {:.2f}'.format(valor,final))
elif modo == '3':
    soma = valor/2
    print('A sua compra deu {:.2f} e fica divido em duas parcelas de {:.2f}'.format(valor,soma))
elif modo =='4':
    pagamento = valor/3 +(valor*20/100)
    print('sua compra deu {:.2f} e divido 3 vezes aumenta 20%. portanto cada parcela fica por {:.2f}'.format(valor,pagamento))
    