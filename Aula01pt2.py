from os import system
system('cls')

nome = input('Digite seu nome completo: ')

print('quantidade de caracteres: ', len(nome))
print('Nome em maiúsculo: ', nome.upper())
print('Primeira letra maiúscula: ', nome.capitalize())
espaco = nome.find(' ')
print('Somente o primeiro nome: ', nome[0:espaco])
print('Nome sem espaço: ', nome.replace('.', ''))
print('tem somente letras? ', nome.replace(' ', '').isalpha())
print('Primeira letra em maiúsculo: ', nome.capitalize())
print('Olá {} '.format(nome))