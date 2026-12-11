n = soma = quantidade = 0
while True:
    n = int(input('Digite um número: [999 Para parar]'))
    if n ==999:
        break
    soma +=n
    quantidade+=1
print('Fim do programa. A soma entre eles foi {} e a quantidade total de números foi {}'.format(soma,quantidade))
