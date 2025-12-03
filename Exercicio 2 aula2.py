print('Temos três opções; Soma(1), Subtração(2), Multiplicaçao(3)')
opcao =int(input('Selecione uma opção:'))
if opcao == 1:
    numero1 = int(input('Digite um numero para ser somado:'))
    numero2 = int(input('Digite outro numero para ser somado:'))
    resultado = numero1 + numero2
    print('O resultado é' ,resultado)
elif opcao == 2:
    numero1 = int(input('Digite um numero para ser subtraido:'))
    numero2 = int(input('Digite outro numero para ser subtraido:'))
    resultado = numero1 - numero2
    print('O resultado é' ,resultado)
elif opcao == 3:
    numero1 = int(input('Digite um numero para ser multiplicado:'))
    numero2 = int(input('Digite outro numero para ser multiplicado:'))
    resultado = numero1 * numero2
    print('O resultado é' ,resultado)
else:
    print('Essa opção não existe')

