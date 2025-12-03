valorcompra = float(input('Qual o valor da compra?'))
cliente = input('você é um clinete VIP? s/n:')

if valorcompra >= 200 or cliente == 's':
    desconto = valorcompra * 0.1
    valorfinal = valorcompra - desconto
    print('O valor final será de R$' ,valorfinal)
else:
    print('O valor final será de R$' ,valorcompra)