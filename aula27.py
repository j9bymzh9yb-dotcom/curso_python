"""
Fatiamento de strings

Fatiamento de strings é uma técnica que permite acessar partes 
específicas de uma string usando índices. Em Python, você pode usar 
colchetes [] para fatiar strings.

Fatiamento [i:f:p] [::]
Obs.: a função len retorna a quantidade de caracteres da string
i - índice inicial (inclusivo)
f - índice final (exclusivo)
p - passo (quantos caracteres pular)

 012345678
 Olá mundo
-987654321
"""

variavel = 'Olá mundo'
print(variavel[-4])
print(variavel[0:5])
print(variavel[-8:-2])
print(len(variavel))

print(variavel[0:9:2])
print(variavel[::-1])

# print(variavel[4:8])  # Do índice 4 até o índice 8 (exclusivo)
# print(variavel[0:5])  # Do índice 0 até o índice 5 (exclusivo)
# print(variavel[::2])  # Todos os caracteres, pulando de 2 em 2
# print(variavel[::-1]) # Todos os caracteres, em ordem inversa