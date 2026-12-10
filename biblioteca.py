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
    campos= [
        "id", "título", "autor", "gênero",
        "ano", "status", "emprestado_para"
    ]

    with open(ARQUIVO, "w", newlinw="", encoding="utf-8") as arquivo:
        escritor= csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(livros)

def cadastrar_livros():
    livros = carregar_livros()
print("\n--- CADASTRO DE LIVROS ---" )

título= input("Título: ").strip()
autor= input("Autor: ").strip()
genero= input("Gênero: ").strip()
ano= input("Ano de publicação: ").strip()

if not título or not autor or not genero or not ano:
    print("Todos os campos são obrigatórios!")

if not ano.isdigit():
    print("Digite um ano válido!")

novo_id= max([int(livro["id"]) for livro in livros], default=0) + 1

livro= {
    "id": str(novo_id),
    "título": título,
    "autor": autor,
    "gênero": genero,
    "ano": ano,
    "status": "Disponível",
    "emprestado_para": ""
}


