m1 = int(input('Digite o primeiro valor:'))
m2 = int(input('Digite o segundo valor:'))
opção = 0
while opção!=5:
    print('''  [1] Soma
      [2] Multiplicar
      [3] Maior
      [4] Novos números
      [5] Sair do programa''')
    opção = int(input('Qual é a sua opção? '))
    if opção==1:
        soma = m1+m2
        print('A soma entre {} e {} é {}'.format(m1,m2,soma))
    elif opção ==2:
        multiplicação = m1*m2
        print('A multiplicação entre {}x{}={}'.format(m1,m2,multiplicação))
    elif opção==3:
        if m1>m2:
            maior = m1
        else:
            maior = m2
            print('O maior valor entre {} e {} é {}'.format(m1,m2,maior))
    elif opção==4:
        print('Digite novos números')
        m1 = int(input('Digite o primeiro valor:'))
        m2 = int(input('Digite o segundo valor:'))
    elif opção==5:
        print('Programa finalizado')
print('Fim do programa. Volte sempre')
