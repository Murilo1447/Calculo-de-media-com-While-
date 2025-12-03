cargo = input('Qual é o seu cargo?: ')
senha = int(input('Qual é a sua senha?: '))
horarioa = int(input('Qual foi o horário de acesso?: '))

if cargo =='Diretor'or cargo == 'Gerente' and senha == 1234 and 8 >= horarioa <=18:
     print('Entrada permitida')
else:
    print('Entrada não permitida')