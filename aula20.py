'''def lin():
 print('-='*30)
print('CURSO EM VIDEO')
lin()
print('PYTHON')
lin()
print('KHIELITON')'''
'''def titulo(txt):
    print('-='*30)
    print(txt)
    print('-='*30)
titulo('CURSO EM VÍDEO')
titulo('EM PYTHON')
titulo('KHIELITON')'''
'''def soma(a,b):
    print(f'A = {a} e B = {b}')
    s = a+b
    print(f'A+B={s}')
soma(a =4,b =5)'''

def contador(*núm):
     tam = len(núm)
     print(f'Recebi os valor {núm} e são ao todo {tam} números')
contador(5,7,3)
contador(8,0)
contador(4,4,7,6,2)

'''def dobra(ist):
    pos = 0
    while pos<len(ist):
       ist[pos]*=2
       pos+=1

valores = [6,2,3,4,5,1,2]
dobra(valores)
print(valores)'''

'''def contagem(n):
    for i in range(1,n+1):
        print(f'{i}',end=' ')
    print('Fim')
contagem(10)'''
    



