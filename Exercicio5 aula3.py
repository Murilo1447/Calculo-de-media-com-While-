from selectors import SelectSelector

idade = int(input('Qual a sua idade?:'))
renda = float(input('Qual é a sua renda?:'))
tempemprego = int(input('Qual o seu tempo de emprego? (anos) :'))
inadimp = input('Tem historico de inadimplencia s/n:')

if 25 >= idade <= 60 and renda > 4000 and tempemprego > 2 and inadimp == 'n':
    print(input('Crédito aprovado'))
else:
    print('Crédito não aprovado')
