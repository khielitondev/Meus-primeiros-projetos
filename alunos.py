for i in range(30):
    print(f'aluno número{i+1}:')
    nota1 = float(input('Digite a primeira nota:'))
    nota2 = float(input('Digite a segunda nota:'))
    media = (nota1+nota2)/2
    print('A media é:',media)

    if media>7:
      print('Aprovado') 
    elif media<7 and media>4:
       print('Recuperação')
    else:
       print('Reprovado')