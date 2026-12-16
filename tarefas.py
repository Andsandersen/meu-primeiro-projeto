tarefas = []

while True:
    tarefa = input('Digite uma tarefa (ou sair para terminar): ')
    if tarefa == 'sair':
        break
    tarefas.append(tarefa)
    print('Tarefa adicionada!')

print('Suas tarefas:')
for t in tarefas:
    print('-', t)