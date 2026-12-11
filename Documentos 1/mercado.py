morango = float(input('Digite a quantidade de kg de morango:'))
maça = float(input('Digite a quantidade de kg sw maça:'))
preço = 0
valor = 0

if morango<=5:
    preço = morango*2.50
else:
    preço = morango*2.20

    if maça<5:
        valor = maça*1.80
    else:
        valor = maça*1.50
        peso = maça+morango
        total = valor+preço
        if peso>8 or total>25:
            total = total*0.90
            print('O valor total é:', total)
