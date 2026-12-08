# Aula: Criando meu primeiro arquivo do SQLite (db.sqlite3)

import sqlite3
from pathlib import Path


ROOT_DIR = Path(__file__).parent  # pasta onde está esse arquivo .py
DB_NAME = 'db.sqlite3'            # nomeia o banco a ser criado
DB_FILE = ROOT_DIR / DB_NAME      # monta um caminho pasta com o nome

connection = sqlite3.connect(DB_FILE) # abre a conexão e cria o arquivo do banco se ele não existir
cursor = connection.cursor()   # permite o trabalho dentro da base de dados

# SQL

cursor.close()        # é fechado primeiro, depende do connection para existir
connection.close()    # é fechado depois, fecha a conexão geral