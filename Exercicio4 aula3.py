renda = float(input('Qual é a sua Renda? R$: '))
idade = int(input('Qual é a sua idade?: '))
divida = input('Tem nome limpo? s/n:')

if renda > 3000 and  21 >= idade <=65 and divida == 's':
    print('Aprovado')
else:
    print('Negado')