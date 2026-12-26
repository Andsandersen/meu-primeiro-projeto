nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))
nota3 = float(input("Nota 3: "))

media = (nota1 + nota2 + nota3) / 3

print("Sua media foi:", media)

if media >= 7:
    print("Aprovado! Parabens!")
elif media >= 5:
    print("Recuperacao, quase la!")
else:
    print("Reprovado, nao desiste!")