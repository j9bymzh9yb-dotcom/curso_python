"""
Formatação básica de strings
s - string
d - int
f - float
.<número de dígitos>f
x ou X - Hexadecimal
(Caractere) (><^) (quantidade)
> - esquerda
< - direita
^ - centralizado
Sinal - + ou -
Ex.: 0>-100,.1f
Conversartion flags - !r !s !a
"""
variavel = 'Abc'
print(f'{variavel}')
print(f'{variavel:$>10}.')
print(f'{variavel:$<10}.')
print(f'{variavel:$^10}.')

print(f'{1000.48765:0=+10,.1f}')
print(f'O hexadecimal de 1500 é {1500:08x}')