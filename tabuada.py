numero = int(input("Qual tabuada voce quer? "))

print("Tabuada do", numero)

for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)