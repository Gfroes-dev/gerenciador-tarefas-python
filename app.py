import json
import os

CAMINHO_ARQUIVO = os.path.join(os.path.dirname(__file__), 'tarefas.json')

tarefas = []


def carregar_tarefas():
    global tarefas
    if os.path.exists(CAMINHO_ARQUIVO):
        try:
            with open(CAMINHO_ARQUIVO, 'r') as arquivo:
                tarefas = json.load(arquivo)
        except json.JSONDecodeError:
            tarefas = []


def salvar_tarefas():
    with open(CAMINHO_ARQUIVO, 'w') as arquivo:
        json.dump(tarefas, arquivo, indent=4, ensure_ascii=False)


def menu():
    print('\n--- MENU ---')
    print('1 - Adicionar tarefa')
    print('2 - Listar tarefas')
    print('3 - Concluir tarefa')
    print('4 - Remover tarefa')
    print('5 - Sair')


def adicionar_tarefa():
    descricao = input('Digite a descrição da tarefa: ')
    tarefa = {
        'descricao': descricao,
        'concluida': False
    }
    tarefas.append(tarefa)
    salvar_tarefas()
    print('Tarefa adicionada com sucesso!')


def listar_tarefas():
    if not tarefas:
        print('Nenhuma tarefa cadastrada.')
        return

    print('\n--- TAREFAS ---')
    for i, tarefa in enumerate(tarefas, start=1):
        status = '✔️' if tarefa['concluida'] else '❌'
        print(f"{i} - {tarefa['descricao']} [{status}]")


def concluir_tarefa():
    listar_tarefas()
    if not tarefas:
        return

    try:
        numero = int(input('Digite o número da tarefa concluída: '))
        if 1 <= numero <= len(tarefas):
            tarefas[numero - 1]['concluida'] = True
            salvar_tarefas()
            print('Tarefa marcada como concluída!')
        else:
            print('Número inválido.')
    except ValueError:
        print('Digite um número válido.')


def remover_tarefa():
    listar_tarefas()
    if not tarefas:
        return

    try:
        numero = int(input('Digite o número da tarefa a remover: '))
        if 1 <= numero <= len(tarefas):
            removida = tarefas.pop(numero - 1)
            salvar_tarefas()
            print(f"Tarefa '{removida['descricao']}' removida com sucesso!")
        else:
            print('Número inválido.')
    except ValueError:
        print('Digite um número válido.')


def main():
    carregar_tarefas()
    opcao = ''
    while opcao != '5':
        menu()
        opcao = input('Escolha uma opção: ')

        if opcao == '1':
            adicionar_tarefa()
        elif opcao == '2':
            listar_tarefas()
        elif opcao == '3':
            concluir_tarefa()
        elif opcao == '4':
            remover_tarefa()
        elif opcao == '5':
            print('Saindo do sistema...')
        else:
            print('Opção inválida.')


main()
