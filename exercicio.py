custo = float(input('digite o preço de custo do produto:R$'))
percentual = float(input('digite a porcentagem de acréscimo:'))
valor = custo+(custo * percentual/100)
print(f'O produto que custou R${custo:.2f} será vendido por R${valor:.2f}')
