import random

escolha = input("Par ou impar? ")
voce = int(input("Seu numero (0 a 10): "))
computador = random.randint(0, 10)

soma = voce + computador

print("Voce jogou:", voce)
print("Computador jogou:", computador)
print("Soma:", soma)

if soma % 2 == 0:
    resultado = "par"
else:
    resultado = "impar"

print("Deu", resultado)

if escolha == resultado:
    print("Voce ganhou!")
else:
    print("Computador ganhou!")