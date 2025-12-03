soma = 0
qnt = 0

while True:
    n = int(input('Digite uma nota: '))
    if n == -1:
        break

    soma = soma + n
    qnt = qnt + 1

if qnt > 0:
    media = soma/qnt
    print("A média das notas é:", media)
else:
    print("Nenhuma nota válida foi digitada.")