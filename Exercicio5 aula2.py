usuario = input('digite seu usuario:')

if usuario == 'admin':
    senha = input('Digite sua senha:')
    if senha == '1234':
        print('acesso permitido')
    else:
        print('senha incorreta')
else:
    print('usuario incorretos')


