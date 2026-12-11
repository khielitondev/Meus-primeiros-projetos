print("--- INTERROGATÓRIO POLICIAL ---")
print("Responda apenas com 'sim' ou 'não'.\n")

respostas = 0

p1 = input('Telefonou para a vítima? ').lower().strip()
if p1 == 'sim' or p1 == 's':
    respostas+=1

p2 = input('Esteve no local do crime? ').lower().strip()
if p2 == 'sim' or p2 == 's':
   respostas+=1

p3 = input('Mora perto da vítima? ').lower().strip()
if p3 == 'sim' or p3 == 's':
    respostas+=1

p4 = input('Devia para a vítima? ').lower().strip()
if p4 == 'sim' or p4 == 's':
    respostas+=1

p5 = input('Já trabalhou com a vítima? ').lower().strip()
if p5 == 'sim' or p5 == 's':
    respostas+=1

print('\n--- VEREDITO ---')
if respostas == 5:
    print('Classificação: ASSASSINO!')
elif respostas >= 3:
    print('Classificação: CÚMPLICE!')
elif respostas == 2:
    print('Classificação: SUSPEITA!')
else:
    print('Classificação: INOCENTE.')
  