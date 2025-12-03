nome = input('Digite seu nome: ')
idade = int(input('Digite sua idade:'))
termos = input('Aceita os termos? s/n:')

espaco = nome.find(' ')
if idade >= 18 and termos == 's':
    print('Olá',nome[0:espaco].capitalize(),', cadastro realizado com sucesso!')
elif idade <= 17 and termos == 'n':
    print('Os termos e idade não foram aceitos')
elif idade <= 17:
        print('O cadastro não foi realizado, é necessario ter 18 anos ou mais')
elif termos == 'n':
    print('O cadastro não foi realizado, os termos não foram aceitos')
