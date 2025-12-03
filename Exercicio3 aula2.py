bebida = input("Você quer uma bebida? s/n:")
if bebida == "s" :
    idade = int(input('Digite sua idade:'))
    if idade >= 18 :
        print('Você pode comprar uma Bebida')
    else:
        print('Você não pode comprar uma Bebida')
else: print('Compre outra coisa')
