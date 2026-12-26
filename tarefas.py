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

remover = input('Qual tarefa voce quer remover? ')
if remover in tarefas:
    tarefas.remove(remover)
    print('Tarefa removida!')
else:
    print('Essa tarefa nao esta na lista')

print('Suas tarefas agora:')
for t in tarefas:
    print('-', t)