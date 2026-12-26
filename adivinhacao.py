import random

numero = random.randint(1, 10)
tentativa = 0
tentativas = 0

print("Pensei num numero de 1 a 10, tenta adivinhar!")

while tentativa != numero:
    tentativa = int(input("Seu palpite: "))
    tentativas = tentativas + 1
    if tentativa < numero:
        print("Maior!")
    elif tentativa > numero:
        print("Menor!")
    else:
        print("Acertou! Era", numero, "em", tentativas, "tentativas!")