print('1 - Reais para Dolar')
print('2 - Celsius para Fahrenheit')
opcao = input('Escolha 1 ou 2: ')

if opcao == '1':
    reais = float(input('Quantos reais? '))
    dolar = reais / 5
    print('Isso da', dolar, 'dolares')
elif opcao == '2':
    celsius = float(input('Quantos graus Celsius? '))
    fahrenheit = celsius * 1.8 + 32
    print('Isso da', fahrenheit, 'Fahrenheit')
else:
    print('Opcao invalida!')
