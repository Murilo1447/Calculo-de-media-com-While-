qntpessoas = int(input('Qual é a quantidade de pessoas?:'))
crianca = input('Tem crianças? s/n:')

if qntpessoas > 2 or crianca == 's':
    print('A reserva está permitida')
else:
    print ('a reserva não foi permitida')