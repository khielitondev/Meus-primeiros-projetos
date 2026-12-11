from datetime import date
atual = date.today().year
totmaior = 0
totmenor = 0
for c in range(1,8):
    ano = int(input('Digite o ano de nascimento da {} :'.format(c)))
    idade = atual - ano
    if idade>=21:
        totmaior+=1
    else:
        totmenor+=1
print('O número total de pessoas maiores de idade é {} '.format(totmaior))
print('O número total de pessoas menores de idade é'.format(totmenor))