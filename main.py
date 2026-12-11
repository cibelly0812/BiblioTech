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