import random

opcoes = ['pedra', 'papel', 'tesoura']
computador = random.choice(opcoes)

jogador = input('Escolha pedra, papel ou tesoura: ')

print('Voce escolheu:', jogador)
print('Computador escolheu:', computador)

if jogador == computador:
    print('Empate!')
elif jogador == 'pedra' and computador == 'tesoura':
    print('Voce venceu!')
elif jogador == 'papel' and computador == 'pedra':
    print('Voce venceu!')
elif jogador == 'tesoura' and computador == 'papel':
    print('Voce venceu!')
else:
    print('Computador venceu!')