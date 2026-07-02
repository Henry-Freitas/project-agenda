contatos = []


def mostrar_menu():
    print("\n===== AGENDA DE CONTATOS =====")
    print("1 - Adicionar contato")
    print("2 - Listar contatos")
    print("3 - Editar contato")
    print("4 - Deletar contato")
    print("5 - Marcar/Desmarcar favorito")
    print("6 - Sair")


def adicionar_contato():
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    email = input("Email: ")

    contato = {
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "favorito": False
    }

    contatos.append(contato)
    print("Contato adicionado com sucesso!")


def listar_contatos():
    if len(contatos) == 0:
        print("Nenhum contato cadastrado.")
        return

    print("\n===== CONTATOS =====")

    for i, contato in enumerate(contatos):
        if contato["favorito"]:
            estrela = "★"
        else:
            estrela = " "

        print(f"{i + 1}. [{estrela}]")
        print(f"Nome: {contato['nome']}")
        print(f"Telefone: {contato['telefone']}")
        print(f"Email: {contato['email']}")
        print("------------------------")


def editar_contato():
    listar_contatos()

    if len(contatos) == 0:
        return

    indice = int(input("Número do contato: ")) - 1

    if indice >= 0 and indice < len(contatos):
        contatos[indice]["nome"] = input("Novo nome: ")
        contatos[indice]["telefone"] = input("Novo telefone: ")
        contatos[indice]["email"] = input("Novo email: ")

        print("Contato atualizado!")
    else:
        print("Contato inválido.")


def deletar_contato():
    listar_contatos()

    if len(contatos) == 0:
        return

    indice = int(input("Número do contato: ")) - 1

    if indice >= 0 and indice < len(contatos):
        contatos.pop(indice)
        print("Contato removido!")
    else:
        print("Contato inválido.")


def favoritar_contato():
    listar_contatos()

    if len(contatos) == 0:
        return

    indice = int(input("Número do contato: ")) - 1

    if indice >= 0 and indice < len(contatos):
        contatos[indice]["favorito"] = not contatos[indice]["favorito"]

        if contatos[indice]["favorito"]:
            print("Contato marcado como favorito!")
        else:
            print("Contato removido dos favoritos!")
    else:
        print("Contato inválido.")


while True:

    mostrar_menu()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_contato()

    elif opcao == "2":
        listar_contatos()

    elif opcao == "3":
        editar_contato()

    elif opcao == "4":
        deletar_contato()

    elif opcao == "5":
        favoritar_contato()

    elif opcao == "6":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")