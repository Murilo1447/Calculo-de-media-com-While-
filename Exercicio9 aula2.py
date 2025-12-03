nivel = input(''' Qual é o seu nivel? 
    1 - Moderador, 
    2 - Administrador, 
    3 - Usuario
    Digite seu nivel: ''')

if nivel == '1':
    print('Bem vindo Moderador')
elif nivel == '2':
    print('Bem vindo Administrador')
elif nivel == '3':
    print('Bem vindo Usuario')
else:
    print('Nivel não existente')