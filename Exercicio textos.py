from os import system
system('cls')

nome = input('Digite seu nome completo: ')
cpf = input('Digite seu cpf:')
idade = input('Digite sua idade: ')

espaco = nome.find(' ')
print('Olá ', nome[0:espaco].capitalize(),', sua idade é' ,idade,'anos')
print('cpf: ', cpf.replace('.', '').replace('-', ''))

print(type(nome))
print(type(idade))
print(type(cpf))

