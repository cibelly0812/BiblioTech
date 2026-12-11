from biblioteca import (
    cadastrar_livro,
    listar_livros,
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
        print("2 - Listar livros")
        print("3 - Pesquisar livro")
        print("4 - Editar livro")
        print("5 - Excluir livro")
        print("6 - Realizar empréstimo")
        print("7 - Registrar devolução")
        print("8 - Consultar disponibilidade")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ")
            
        if opcao == "1":
                cadastrar_livro()

        elif opcao == "2":
                listar_livros()

        elif opcao == "3":
              buscar_livro()

        elif opcao == "4":
              editar_livro()

        elif opcao == "5":
              excluir_livro()

        elif opcao == "6":
              realizar_emprestimo()

        elif opcao == "7":
              registrar_devolucao()

        elif opcao == "8":
              consultar_disponibilidade()

        elif opcao == "0":
              print("Sistema encerrado. Até mais!")
              break

        else:
              print("Opção inválida! Tente novamente.")

        if __name__ == "__main__":
            menu_principal()