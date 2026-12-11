temperaturas = []
cidades = []

continuar = 0

while continuar==0:
    cidade = input("Bota o nome da cidade: ")
    cidades.append(cidade)
    temperatura = int(input("Bota a temperatura: "))
    temperaturas.append(temperatura)
    continuar = int(input("Deseja continuar [Digite 0 para sim e 1 para não]"))

for  i in range(len(temperaturas)):
    if temperaturas[i] > 30:
        print(f"A cidade {cidades[i]} tem temperatura acima de 30 graus")
    else:
        print(f"A cidade {cidades[i]} tem temperaturas abaixo de 30 graus")
print(cidades,temperaturas)

temperaturasCopia = temperaturas.copy()
temperaturasCopia.sort()
posição = temperaturas.index(temperaturasCopia[-2])
cidade = cidades[posição]


print(f"A cidade {cidade} tem a segunda maior temperatura , {temperaturas[posição]}")

