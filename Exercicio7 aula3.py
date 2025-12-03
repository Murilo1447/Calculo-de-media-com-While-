idade = int(input("Idade: "))
febre = input("Tem febre? (s/n): ")
tosse = input("Tem tosse? (s/n): ")
falta_ar = input("Tem falta de ar? (s/n): ")
grupo_risco = input("Faz parte do grupo de risco? (s/n): ")

sintomas = 0

if febre == "s":
    sintomas = sintomas + 1

if tosse == "s":
    sintomas = sintomas + 1

if falta_ar == "s":
    sintomas = sintomas + 1

idade_ou_risco = idade > 60 or grupo_risco == "s"

if idade_ou_risco or sintomas >= 2:
    print("Encaminhar para ATENDIMENTO PRIORITÁRIO.")
else:
    print("Encaminhamento padrão.")