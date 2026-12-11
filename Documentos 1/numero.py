n1 = int(input('Digite o primeiro numero:'))
n2 = int(input('Digite o segundo numero:'))
print('operações disponiveis:\n[+]soma\n[-]substração\n[*]multiplicação\n[/]divisão')
operação = input('Digite o simbolo da  operação que deseja realizar:')
if  operação=='+':
    resultado = n1+n2
elif operação == '-':
    resultado = n1-n2
elif operação == '*':
    resultado = n1*n2
elif operação == '/':
    resultado = n1/n2
else:
    print('operação invalida')
    resultado = None