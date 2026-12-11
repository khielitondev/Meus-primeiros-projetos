litro = int(input('Quanto litros você quer colocar?:'))
combustivel = input('digite o tipo que vc quer colocar(A-alcool ou G-gasolina):').upper().strip()
preço = 0

if combustivel == 'A':
    base = 1.90
    if litro <= 20:
        preço = base * 0.97
    elif litro > 20:
        preço = base * 0.95

elif combustivel == 'G':
    base = 2.50
    if litro <= 20:
        preço = base * 0.96
    elif litro > 20:
        preço = base * 0.94

total = litro * preço
print('o valor total é:', total)