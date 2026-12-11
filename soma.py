n1 = int(input('Digite um valor: '))
n2 = int(input('Digite o segundo valor: '))
opção = 0

while opção != 5:
    print('''    [1] somar
    [2] Multiplicar
    [3] maior
    [4] novos números
    [5] sair do programa''')
    
    # Agora a pergunta está DENTRO do while (com espaços na esquerda)!
    opção = int(input('Qual é a sua opção? '))