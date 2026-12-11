from biblioteca import (
    cadastrar_livro,
    buscar_livro,
    editar_livro,
    excluir_livro,
    realizar_emprestimo,
    registrar_devolucao,
    consultar_disponibilidade
)


def menu_principal():

    while True:
        print("\n" + "=" * 40)
        print("        BIBLIOTECH - BIBLIOTECA")
        print("=" * 40)

        print("1 - Cadastrar livro")
        print("2 - Pesquisar livro")
        print("3 - Editar livro")
        print("4 - Excluir livro")
        print("5 - Realizar empréstimo")
        print("6 - Registrar devolução")
        print("7 - Consultar disponibilidade")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            cadastrar_livro()

        elif opcao == "2":
         buscar_livro()
         input("\nPressione ENTER para voltar ao menu...")

        elif opcao == "3":
            editar_livro()

        elif opcao == "4":
            excluir_livro()

        elif opcao == "5":
            realizar_emprestimo()

        elif opcao == "6":
            registrar_devolucao()

        elif opcao == "7":
         consultar_disponibilidade()
         input("\nPressione ENTER para voltar ao menu...")

        elif opcao == "0":
            print("\nSistema encerrado. Até mais!")
            break

        else:
            print("\nOpção inválida! Tente novamente.")


if __name__ == "__main__":
    menu_principal()