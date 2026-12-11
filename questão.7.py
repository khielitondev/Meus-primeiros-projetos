n = int(input('Digite o valor para n: '))
h = 0
for i in range(1,n+1):
    h += 1/i
print(f'O valor de h quando o n é {n} é igual {h:.2f}')