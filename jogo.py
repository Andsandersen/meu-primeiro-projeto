import random

secreto = random.randint(1, 100)
palpite = 0
tentativas = 0
while palpite != secreto:
    palpite = int(input('Adivinhe o numero de 1 a 100: '))
    tentativas = tentativas + 1
    if palpite < secreto:
        print('Tente um numero maior')
    elif palpite > secreto:
        print('Tente um numero menor')
    else:
        print('Acertou! Era', secreto)
        print('Voce acertou em', tentativas, 'tentativas')

