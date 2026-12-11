import math
angulo = float(input('Digite o valor do angulo desejado:'))
sen = math.sin(math.radians(angulo))
print('O ângulo tem tanto {} o seno do ângulo é {:.2f}'.format(angulo,sen))
cos = math.cos(math.radians(angulo))
print('O valor do angulo tem tanto {} o cosseno do angulo é {:.2f}'.format(angulo,cos))
tan = math.tan(math.radians(angulo))
print('O valor do angulo tem tanto {} a tangente do angulo é {:.2f}'.format(angulo,tan))