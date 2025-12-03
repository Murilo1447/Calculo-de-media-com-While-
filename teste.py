lado1 = float(input("Digite o primeiro lado do triangulo: "))
lado2 = float(input("Digite o segundo lado: "))
lado3 = float(input("Digite o terceiro lado: "))

if lado1 == lado2 == lado3:
    print("Triangulo Equilatero")
elif (lado1 == lado2 != lado3):
    if (lado2 == lado3 != lado1):
        if (lado1 == lado3 != lado2):
            print("Triangulo isosceles ")
elif lado1 != lado2 != lado3 != lado1:
    print("triangulo escaleno")