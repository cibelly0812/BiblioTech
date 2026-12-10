import csv
import os

ARQUIVO = "livros.csv"

def carregar_livros():
    if not os.path.exists(ARQUIVO):
        return []