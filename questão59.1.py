n1 = int(input('Digite um valor:'))
n2 = int(input('Digite o segundo valor:'))
opção = 0
while opção!=5:
    print('''   [1] somar
         [2] Multiplicar
         [3]maior
         [4]novos números
         [5] sair do programa''')
    opção = int(input('Qual é a sua opcão? '))
    if opção==1:
        soma = n1+n2
        print('A soma entre {} e {} é {}'.format(n1,n2,soma))
    elif opção==2:
        print('{}x{}={}'.format(n1,n2,n1*n2))
    elif opção==3:
        if n1>n2:
            maior = n1
        else:
            maior =n2
            print('O maior número é {}'.format(maior))
    elif opção==4:
        print('Digite novos valores')
        n1 = int(input('Digite o primeiro valor:'))
        n2 = int(input('Digite o segundo valor:'))
    elif opção==5:
        print('Fim do programa. volte sempre')