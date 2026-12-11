print("-="*20)
print("    CONCESSIONÁRIA DO KAKAAAAAAAAAAAAA")
print("-="*20)
lista_veiculos = []
lista_velocidades = []
soma = 0
divisor = 0
continuar = "s"

while continuar == "s":
    veiculo = str(input("digite seu veículo :"))
    lista_veiculos.append(veiculo)
    velocidade =float(input("digite sua velocidade em (km/h) :"))
    divisor+=1
    soma += velocidade
    lista_velocidades.append(velocidade)
    continuar = input("você deseja continuar(s/n)? :")

for i in range(len(lista_veiculos)):
    if lista_velocidades[i] > 80 :
        print(lista_veiculos[i],"a sua velocidade é ",lista_velocidades[i])

copia_velocidades = lista_velocidades.copy()
copia_velocidades.sort()
segundo_maior = copia_velocidades[-2]
posicao =lista_velocidades.index(segundo_maior)
nome_do_segundo =lista_veiculos[posicao]
media = soma/divisor
print(f'{nome_do_segundo},tem a segunda maior velocidade',lista_velocidades[posicao])
print(media)

