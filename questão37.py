a = int(input('Digite um valor qualquer:'))
print('''Escolha uma das bases para conversão:
[ 1 ] converter para BINARIO
[ 2 ] converter para OCTAL
[ 3 ] converter para HEXADECIMAL''')
opção = int(input('Sua opção:'))
if opção ==1:
  print(' {} convertido para binario é {}'.format(a,bin(a)[2:]))
elif opção ==2:
  print('o valor de {} na base octal é {}'.format(a,oct(a)[2:]))
elif opção ==3:
  print('O valor de {} na base hexadecimal é {} '.format(a,hex(a)[2:]))
else:
  print('Invalido')