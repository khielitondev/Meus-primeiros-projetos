n = int(input('Digite quantos quadrilateos você quer calcular:'))
for i in range(n):
   print(f'\n---quadrilateros{i+1}---')
   lado = float(input('Digite o valor do lado :'))
   area= lado*lado
   print('o valor da area dos quadrilateros é:',area)