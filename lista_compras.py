lista = []

while True:
    item = input("Digite um item ou 'sair' para terminar: ")

    if item == "sair":
        break

    lista.append(item)
    print("Adicionado:", item)

print("\nSua lista de compras:")
for i, item in enumerate(lista, 1):
    print(f"{i}. {item}")

print(f"Total: {len(lista)} itens")

remover = input("\nQuer remover algum? Digite o numero ou 'nao': ")

if remover != "nao":
    numero = int(remover)
    removido = lista.pop(numero - 1)
    print("Removido:", removido)

    print("\nLista final:")
    for i, item in enumerate(lista, 1):
        print(f"{i}. {item}")
    print(f"Total: {len(lista)} itens")
else:
    print("Lista pronta, boas compras!")