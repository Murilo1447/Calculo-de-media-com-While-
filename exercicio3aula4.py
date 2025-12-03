login = input('Digite o login: ')
senha = input('Digite uma senha: ')
contador = 1
while senha != 'admin' or login != 'Giulya':
    print('Usuario ou Senha incorretos\nDigite novamente')
    login = input('Digite o login: ')
    senha = input('Digite uma senha: ')
    contador = contador + 1
    if contador >= 5:
        print('Tentativas excedidas')
        break
    elif senha == 'admin' and login == 'Giulya':
        print('Senha correta')

