soma1 = 0
soma2 = 0
soma3 = 0
quantidade_regular = 0
quantidade_otimo = 0
quantidade_bom = 0
espectador = 15
for i in range(1,15):
    idade = int(input('Digite sua idade: '))
    a = int(input('Digite sua opinião sobre o filme(3-ótimo, 2-bom,1-regular): '))
    if a==3:
        soma1+=idade
        quantidade_otimo+=1
        media = soma1/quantidade_otimo
    if a==2:
        soma2+=idade
        quantidade_bom+=1
        media1 =soma2/quantidade_bom
        dado = (quantidade_bom/espectador)*100
    if a ==1:
       soma3+=idade
       quantidade_regular+=1

print(f'A media das pessoas que disseram que foi ótimo foi {media}')
print(f'A quantidade de pessoas que avaliaram como regular foi {quantidade_regular}')
print(f'A porcentagem a respeito das pessoas que digitaram bom em relação aos espectadores é {dado}')