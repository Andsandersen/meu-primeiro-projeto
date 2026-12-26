a = float(input('Primeiro numero: '))
b = float(input('Segundo numero: '))
op = input('Qual operacao? + - * / : ')

if op == '+':
    print('Resultado:', a + b)
elif op == '-':
    print('Resultado:', a - b)
elif op == '*':
    print('Resultado:', a * b)
elif op == '/':
    print('Resultado:', a / b)
else:
    print('Operacao invalida!')