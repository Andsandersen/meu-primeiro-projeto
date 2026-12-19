lista = []

print("Lista de compras - digite 'sair' para terminar")

while True:
    item = input("Adicionar: ")
    if item == "sair":
        break
    lista.append(item)
    print("Adicionado:", item)

print("Sua lista final:")
for item in lista:
    print("-", item)