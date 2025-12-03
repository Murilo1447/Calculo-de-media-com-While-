lado1 = int(input('Digite o 1°lado:'))
lado2 = int(input('Digite o 2°lado:'))
lado3 = int(input('Digite o 3°lado:'))

if lado1 == lado2 == lado3:
    print('É um triangulo Equilatero')
elif lado1 == lado2 :
    print('É um triangulo Isóceles')
elif  lado2 == lado3 :
    print('É um triangulo Isóceles')
elif lado1 == lado3 :
    print('É um triangulo Isóceles')
else:
    print('É um triangulo Escaleno')
