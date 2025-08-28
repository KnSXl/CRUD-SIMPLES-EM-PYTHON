import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

clear()

banco = []

print(
    f'{'#'*63}\n'
    f'{'='*20} SISTEMA CRUD INICIADO {'='*20}\n'
    f'{'#'*63}'
)

def criar():
    clear()

    print(
        f'{'#'*49}\n'
        f'{'='*20} CRIADOR {'='*20}\n'
        f'{'#'*49}\n'
    )

    while True:
        nome = input('Digite o nome do item: ').strip()

        if not nome:
            print('O campo de nome é obrigatório.')
        else:
            break
    
    while True:
        descricao = input('Digite a descrição do item: ').strip()

        if not descricao:
            print('O campo de descrição é obrigatório.')
        else:
            break
        
    item = {
        'id': len(banco) + 1,
        'nome': nome,
        'descricao': descricao
    }

    banco.append(item)

    clear()

    print(
        'Item criado com sucesso!\n' \
        f"{'-'*20}\n" 
        f'ID: {item['id']}\n' \
        f'Nome: {item['nome']}\n' \
        f'Descrição: {item['descricao']}\n'
        f"{'-'*20}" 
    )

def listar():
    clear()

    print(
        f'{'#'*50}\n'
        f'{'='*20} BUSCADOR {'='*20}\n'
        f'{'#'*50}\n'
    )

    if len(banco) == 0:
        print("Nenhum item foi registrado.")
        return

    idItem = input('Digite o ID do item que deseja buscar ou deixe em branco para exibir todos os itens: ').strip()

    if idItem == '':
        for i, item in enumerate(banco):
            print(
                f"{'-'*20}\n" 
                f"ID: {item['id']}\n" 
                f"Nome: {item['nome']}\n" 
                f"Descrição: {item['descricao']}" 
                f"{'\n' + '-'*20 if i == len(banco) - 1 else ''}"
            )
    else:
        if idItem.isdigit():
            id = int(idItem)
            encontrado = False

            for i, item in enumerate(banco):
                if id == item['id']:
                    print(
                        "\nItem encontrado com sucesso!\n"
                        f"{'-'*20}\n" 
                        f"ID: {item['id']}\n" 
                        f"Nome: {item['nome']}\n" 
                        f"Descrição: {item['descricao']}\n" 
                        f"{'-'*20}"
                    )
                    encontrado = True
                    break

            if not encontrado:
                print(f"Item não encontrado.")
        else:
            print("Por favor, insira um ID válido (Ex: 2025).")


def atualizar():
    clear()

    print(
        f'{'#'*50}\n'
        f'{'='*20} EDITOR {'='*20}\n'
        f'{'#'*50}\n'
    )

    if len(banco) == 0:
        print("Nenhum item foi registrado.")
        return

    idItem = input('Digite o ID do item que deseja atualizar: ').strip()

    if idItem.isdigit():
        id = int(idItem)
        encontrado = False

        for i, item in enumerate(banco):
            if id == item['id']:
                encontrado = True
                print(
                    "\nItem encontrado com sucesso!\n" 
                    f"{'-'*20}\n" 
                    f"ID: {item['id']}\n" 
                    f"Nome: {item['nome']}\n" 
                    f"Descrição: {item['descricao']}\n" 
                    f"{'-'*20}"
                )

                while True:
                    campo = input(
                        "\nQual campo deseja modificar?\n" \
                        "1 - Nome\n" \
                        "2 - Descrição\n" \
                        "3 - Sair\n"

                    )

                    if campo == '1':
                        clear()

                        novoNome = input(f'Digite o novo nome do item ou deixe em branco para manter "{item["nome"]}"): ').strip()
                        if novoNome:
                            item['nome'] = novoNome
                            print(
                                "\nNome atualizado com sucesso!\n" 
                                f"{'-'*20}\n" 
                                f"ID: {item['id']}\n" 
                                f"Nome: {item['nome']}\n" 
                                f"Descrição: {item['descricao']}\n" 
                                f"{'-'*20}"
                            )
                    elif campo == '2':
                        clear()

                        novaDescricao = input(f'Digite a nova descrição ou deixe em branco para manter "{item["descricao"]}"): ').strip()
                        if novaDescricao:
                            item['descricao'] = novaDescricao
                            print(
                                "\nDescrição atualizado com sucesso!\n" 
                                f"{'-'*20}\n" 
                                f"ID: {item['id']}\n" 
                                f"Nome: {item['nome']}\n" 
                                f"Descrição: {item['descricao']}\n" 
                                f"{'-'*20}"
                            )
                    elif campo == '3':
                        break
                    else:
                        print('Opção inválida! Tente novamente.')

                clear()

                print("Item atualizado com sucesso!")
                print(
                    f"{'-'*20}\n" 
                    f'ID: {item['id']}\n' \
                    f'Nome: {item['nome']}\n' \
                    f'Descrição: {item['descricao']}\n'
                    f"{'-'*20}" 
                )
                
                break
        if not encontrado:
            print(f"Item não encontrado.")
    else:
        print("Por favor, insira um ID válido (somente números).")

def deletar():
    clear()

    print(
        f'{'#'*49}\n'
        f'{'='*20} DELETOR {'='*20}\n'
        f'{'#'*49}\n'
    )

    if len(banco) == 0:
        print("Nenhum item foi registrado.")
        return

    idItem = input('Digite o ID do item que deseja deletar: ').strip()

    if idItem.isdigit():
        id = int(idItem)
        encontrado = False

        for i, item in enumerate(banco):
            if id == item['id']:
                encontrado = True
                banco.remove(item)
                clear()
                print(f"Item deletado com sucesso!")
                print(
                    f"{'-'*20}\n" 
                    f'ID: {item['id']}\n' \
                    f'Nome: {item['nome']}\n' \
                    f'Descrição: {item['descricao']}\n'
                    f"{'-'*20}" 
                )
                break
        if not encontrado:
            print("Item não encontrado.")
    else:
        print("Por favor, insira um ID válido (somente números).")

while True:
    opcao = input('\nDigite:\n' \
    'C - Para criar um item.\n' \
    'R - Para listar os itens.\n' \
    'U - Para atualizar um item.\n' \
    'D - Para deletar um item.\n' \
    'S - Para sair.\n').upper()
    
    if opcao == 'C':
        criar()
    elif opcao == 'R':
        listar()
    elif opcao == 'U':
        atualizar()
    elif opcao == 'D':
        deletar()
    elif opcao == 'S':
        clear()
        print(
            f"{'#'*64}\n" \
            f"{'='*20} SISTEMA CRUD ENCERRADO {'='*20}\n" \
            f"{'#'*64}"
        )
        break
    else:
        print('Opção inválida! Tente novamente.')