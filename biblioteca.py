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