compra =  float(input('Digite o valor da compra: '))

if compra > 100:
    desconto = compra * 0.1
    valor_final = compra - desconto
    print('O desconto foi ativado, o valor final da sua compra é de R$' ,valor_final)
else:
    print('O valor da compra é de R$' ,compra)