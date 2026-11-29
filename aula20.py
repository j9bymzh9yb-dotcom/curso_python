primeiro_valor = input('Digite um valor: ')
segundo_valor = input('Digite outro valor: ') 

#if primeiro_valor > segundo_valor:
#    print('O primeiro_valor = ', primeiro_valor,' é maior que o segundo valor')
#else:
#    print('O segundo_valor = ', segundo_valor,' é maior que o primeiro valor')

if primeiro_valor >= segundo_valor:
    print(
        f'Primeiro valor {primeiro_valor} é maior ou igual '
        f'do que {segundo_valor=}'
    )
else:
    print(
        f'Segundo valor {segundo_valor} é maior '
        f'do que {primeiro_valor=}'
    )