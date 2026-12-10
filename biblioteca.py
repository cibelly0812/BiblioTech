import csv
import os

ARQUIVO = "livros.csv"

def carregar_livros():
    if not os.path.exists(ARQUIVO):
        return []

        with open(ARQUIVO, "r", newline="", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            return list(leitor)