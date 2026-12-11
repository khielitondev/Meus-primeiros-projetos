p = float(input('Digite a largura da parede:'))
l = float(input('Digite a altura da parede:'))
a = p*l
print('sua parede tem dimensão {}x{} e a sua área é de {:.2f}m²,'.format(p,l,a))
tinta = a/2
print('Para pintar essa parece, você precisará {:.2f} de L'.format(tinta))