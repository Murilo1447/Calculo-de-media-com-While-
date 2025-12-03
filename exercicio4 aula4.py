n = 0
soma = 0
media = 0
contador = 0
n = int(input('Digite um numero para calcular a media: '))
while n > -1:
    contador = contador + 1
    soma = soma + n
    media = soma / contador
    n = int(input('Digite outro numero para calcular a media: '))
print('A media é',media)
