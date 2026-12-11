palavras = ('Aprender','programar','curso','valor','python','caderno','gratis','estudar',
            'bola','praticar','trabalhar','jogar')
for p in palavras:
    print(f'\n Na palavra{p} temos ',end='')
    for letra in p:
        if letra.lower() in 'aeiou':
         print(letra,end=' ')