a = int(input('Digite um valor para a: '))
b = int(input('Digite um valor para b: '))
resultado = 1
for i in range(b):
    resultado*=a
print(f'a elevando por b é igual {resultado}')