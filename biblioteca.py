import csv
import os

ARQUIVO = "livros.csv"



def carregar_livros():
    if not os.path.exists(ARQUIVO):
        return []

    with open(ARQUIVO, "r", newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        return list(leitor)



def salvar_livros(livros):
    campos = [
        "id", "título", "autor", "gênero",
        "ano", "status", "emprestado_para"
    ]

    with open(ARQUIVO, "w", newline="", encoding="utf-8") as arquivo:
        escritor= csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(livros)



def cadastrar_livro():
    livros = carregar_livros()
    print("\n--- CADASTRO DE LIVROS ---" )

    título = input("Título: ").strip()
    autor = input("Autor: ").strip()
    genero = input("Gênero: ").strip()
    ano = input("Ano de publicação: ").strip()

    if not título or not autor or not genero or not ano:
        print("Todos os campos são obrigatórios!")

    if not ano.isdigit():
        print("Digite um ano válido!")

    novo_id = max([int(livro["id"]) for livro in livros], default=0) + 1

    livro = {
    "id": str(novo_id),
    "título": título,
    "autor": autor,
    "gênero": genero,
    "ano": ano,
    "status": "Disponível",
    "emprestado_para": ""
}

    livros.append(livro)
    salvar_livros(livros)

    print("\nLivro cadastrado com sucesso!")



def listar_livros():
    livros = carregar_livros()

    print("\n--- LIVROS CADASTRADOS ---")

    if not livros:
        print("Nenhum livro encontrado.") 
        return

    for livro in livros:
        print("-" * 40)
        print(f"ID: {livro['id']}")
        print(f"Título: {livro['título']}")
        print(f"Autor: {livro['autor']}")
        print(f"Gênero: {livro['genero']}")
        print(f"Ano: {livro['ano']}")
        print(f"Status: {livro['status']}")


def buscar_livro():
    livros = carregar_livros()

    pesquisa = input("Digite o título do livro: ").strip().lower()
    encontrado = False

    for livro in livros:
        if pesquisa in livro["título"].lower():
            print("Livro encontrado!")
            print(f"ID: {livro['id']}")
            print(f"Título: {livro['título']}")
            print(f"Autor: {livro['autor']}")
            print(f"Gênero: {livro['genero']}")
            print(f"Disponibilidade: {livro['status']}")
            encontrado = True

    if not encontrado:
        print("Livro não encontrado.")


def editar_livro():
    livros = carregar_livros()

    id_livro = input("\nDigite o ID do livro que deseja editar: ")

    for livro in livros:
        if livro["id"] == id_livro:

            print("\nDeixe vazio o campo que não deseja alterar.")

            titulo = input("Novo título: ").strip()
            autor = input("Novo autor: ").strip()
            genero = input("Novo gênero: ").strip()
            ano = input("Novo ano: ").strip()

            if titulo:
                livro["titulo"] = titulo

            if autor:
                livro["autor"] = autor

            if genero:
                livro["genero"] = genero

            if ano:
                if not ano.isdigit():
                    print("Ano inválido. Alteração cancelada.")
                    return

                livro["ano"] = ano

            salvar_livros(livros)

            print("Cadastro atualizado com sucesso!")
            return

    print("Livro não encontrado.")



    def excluir_livro():
     livros = carregar_livros()

    print("\n--- EXCLUIR LIVRO ---")

    id_livro = input("Digite o ID do livro que deseja excluir: ")

    encontrado = False

    for livro in livros:
        if livro["id"] == id_livro:

            encontrado = True

            if livro["status"] == "Emprestado":
                print("Não é possível excluir um livro emprestado.")
                return

            livros.remove(livro)
            salvar_livros(livros)

            print("Livro excluído com sucesso!")
            return

    if not encontrado:
        print("Livro não encontrado.")


    def realizar_emprestimo():
     livros = carregar_livros()

    id_livro = input("\nDigite o ID do livro: ")

    for livro in livros:
        if livro["id"] == id_livro:

            if livro["status"] == "Emprestado":
                print("Este livro já está emprestado.")
                return

            nome = input("Nome de quem está pegando o livro: ").strip()

            if not nome:
                print("O nome é obrigatório.")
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
                print("Este livro não está emprestado.")
                return

            livro["status"] = "Disponível"
            livro["emprestado_para"] = ""

            salvar_livros(livros)

            print("Devolução registrada com sucesso!")
            return

    print("Livro não encontrado.")



def consultar_disponibilidade():
    livros = carregar_livros()

    print("\n--- DISPONIBILIDADE DOS LIVROS ---")

    if not livros:
        print("Nenhum livro cadastrado.")
        return

    for livro in livros:
        print(f"{livro['titulo']} - {livro['status']}") 

