idade = int(input('Qual é a sua idade?'))
emancipado = input('Você é emancipado? s/n')

if idade >= 18:
    print('Você pode tirar a carteira de motorista')
elif emancipado == 's':
    print('Você não tem 18 anos mas pode dirigir')
else:
    print('Você não pode tirar a carteira de motorista')

"""
>= maior ou igual
<= menor ou igual
== igual
>  maior
<  menor
!= diferente

"""