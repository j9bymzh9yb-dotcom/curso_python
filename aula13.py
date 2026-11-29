nome = 'Jonatas Oliveira'
altura = 1.73
peso = 75
imc = peso / (altura * altura)
# imc= peso / altura ** 2

# f-strings - formatação
linha_1 = f'{nome} tem {altura:.2f} de altura'
linha_2 = f'Pesa {peso} quilos e seu IMC é:'
linha_3 = f'{imc:.2f}'

print(linha_1)
print(linha_2)
print(linha_3)

# Jonatas Oliveira tem 1.73 de altura
# pesa 75 quilos e seu IMC é
# ... 