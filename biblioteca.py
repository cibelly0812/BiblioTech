import csv
import os

ARQUIVO = "livros.csv"


def carregar_livros():
    livros = []

    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", newline="", encoding="utf-8") as arquivo:
            leitor = csv.reader(arquivo)
            next(leitor, None)

            for linha in leitor:
                if len(linha) == 7:
                    livro = {
                        "id": linha[0],
                        "titulo": linha[1],
                        "autor": linha[2],
                        "genero": linha[3],
                        "ano": linha[4],
                        "status": linha[5],
                        "emprestado_para": linha[6]
                    }

                    livros.append(livro)

    return livros


def salvar_livros(livros):
    campos = [
        "id", "titulo", "autor", "genero",
        "ano", "status", "emprestado_para"
    ]

    with open(ARQUIVO, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(livros)


def cadastrar_livro():
    livros = carregar_livros()

    print("\n--- CADASTRAR LIVRO ---")

    titulo = input("Título: ")
    autor = input("Autor: ")
    genero = input("Gênero: ")
    ano = input("Ano: ")

    if titulo == "" or autor == "" or genero == "" or ano == "":
        print("Preencha todos os campos!")
        return

    if not ano.isdigit():
        print("Ano inválido!")
        return

    novo_id = len(livros) + 1

    livro = {
        "id": str(novo_id),
        "titulo": titulo,
        "autor": autor,
        "genero": genero,
        "ano": ano,
        "status": "Disponível",
        "emprestado_para": ""
    }

    livros.append(livro)
    salvar_livros(livros)

    print("Livro cadastrado com sucesso!")


def buscar_livro():
    livros = carregar_livros()

    pesquisa = input("\nDigite o título do livro: ")

    encontrado = False

    for livro in livros:
        if pesquisa.lower() in livro["titulo"].lower():
            print("\nLivro encontrado!")
            print("ID:", livro["id"])
            print("Título:", livro["titulo"])
            print("Autor:", livro["autor"])
            print("Gênero:", livro["genero"])
            print("Ano:", livro["ano"])
            print("Status:", livro["status"])

            encontrado = True

    if encontrado == False:
        print("Livro não encontrado.")


def editar_livro():
    livros = carregar_livros()

    id_livro = input("\nDigite o ID do livro: ")

    for livro in livros:
        if livro["id"] == id_livro:

            print("\nDeixe vazio o campo que não deseja alterar.")

            titulo = input("Novo título: ")
            autor = input("Novo autor: ")
            genero = input("Novo gênero: ")
            ano = input("Novo ano: ")

            if titulo != "":
                livro["titulo"] = titulo

            if autor != "":
                livro["autor"] = autor

            if genero != "":
                livro["genero"] = genero

            if ano != "":
                if not ano.isdigit():
                    print("Ano inválido!")
                    return

                livro["ano"] = ano

            salvar_livros(livros)

            print("Livro atualizado com sucesso!")
            return

    print("Livro não encontrado.")


def excluir_livro():
    livros = carregar_livros()

    id_livro = input("\nDigite o ID do livro: ")

    for livro in livros:
        if livro["id"] == id_livro:

            if livro["status"] == "Emprestado":
                print("Livro emprestado não pode ser excluído!")
                return

            livros.remove(livro)
            salvar_livros(livros)

            print("Livro excluído com sucesso!")
            return

    print("Livro não encontrado.")


def realizar_emprestimo():
    livros = carregar_livros()

    id_livro = input("\nDigite o ID do livro: ")

    for livro in livros:
        if livro["id"] == id_livro:

            if livro["status"] == "Emprestado":
                print("Livro já está emprestado!")
                return

            nome = input("Nome de quem vai pegar o livro: ")

            if nome == "":
                print("Digite o nome!")
                return

            livro["status"] = "Emprestado"
            livro["emprestado_para"] = nome

            salvar_livros(livros)

            print("Empréstimo realizado com sucesso!")
            return

    print("Livro não encontrado.")


def registrar_devolucao():
    livros = carregar_livros()

    id_livro = input("\nDigite o ID do livro: ")

    for livro in livros:
        if livro["id"] == id_livro:

            if livro["status"] == "Disponível":
                print("Este livro não está emprestado!")
                return

            livro["status"] = "Disponível"
            livro["emprestado_para"] = ""

            salvar_livros(livros)

            print("Devolução realizada com sucesso!")
            return

    print("Livro não encontrado.")


def consultar_disponibilidade():
    livros = carregar_livros()

    print("\n--- CONSULTAR DISPONIBILIDADE ---")

    if len(livros) == 0:
        print("Nenhum livro cadastrado!")
        return

    id_livro = input("Digite o ID do livro: ")

    encontrado = False

    for livro in livros:
        if livro["id"] == id_livro:
            print("\nLivro encontrado!")
            print("ID:", livro["id"])
            print("Título:", livro["titulo"])
            print("Status:", livro["status"])

            if livro["status"] == "Disponível":
                print("O livro está DISPONÍVEL!")
            else:
                print("O livro está EMPRESTADO!")

            encontrado = True
            break

    if encontrado == False:
        print("Livro não encontrado!")

    print("\nConsulta finalizada!")