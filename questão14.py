from time import sleep
b = int(input('Deseja consultar qual valor da tabuado você deseja??: '))
for i in range(1,11):
    sleep(1)
    print(f'{b}X{i}={b*i}')