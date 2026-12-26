a = int(input('Primeiro numero:'))
b = int(input('Segundo numero:'))
print('Soma:', a + b)
print( 'Subtracao:', a - b)
print('Multiplicacao:', a * b)
print ('Divisao: ', a / b)
num1 = float(input('Digite o primeiro numero: '))
num2 = float(input('Digite o segundo numero: '))
operacao = input('Digite a operacao (+, -, *, /): ')

if operacao == '+':
    print('Resultado:', num1 + num2)
elif operacao == '-':
    print('Resultado:', num1 - num2)
elif operacao == '*':
    print('Resultado:', num1 * num2)
elif operacao == '/':
    print('Resultado:', num1 / num2)
else:
    print('Operacao invalida')