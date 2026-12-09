# Aula: Criando meu primeiro arquivo do SQLite (db.sqlite3)
# Aula: Criando minha primeira tabela no SQLite3 (DBeaver)
# Aula: Inserindo Valores (INSERT INTO), DELETE sem WHERE e zerando a sqlite_sequence

import sqlite3
from pathlib import Path


ROOT_DIR = Path(__file__).parent  # pasta onde está esse arquivo .py
DB_NAME = 'db.sqlite3'            # nomeia o banco a ser criado
DB_FILE = ROOT_DIR / DB_NAME      # monta um caminho pasta com o nome
TABLE_NAME = 'customers'

connection = sqlite3.connect(DB_FILE) # abre a conexão e cria o arquivo do banco se ele não existir
cursor = connection.cursor()   # permite o trabalho dentro da base de dados

#CUIDADO: fazer delete sem where
cursor.execute(
    f'DELETE FROM {TABLE_NAME}'
)
cursor.execute(
    f'DELETE FROM sqlite_sequence WHERE name="{TABLE_NAME}"'
)
connection.commit()

#Cria a tabela
cursor.execute(
    f'CREATE TABLE IF NOT EXISTS {TABLE_NAME}'
    '('
    'id INTEGER PRIMARY KEY AUTOINCREMENT,'
    'name TEXT,'
    'weight REAL'
    ')'
)
connection.commit()  # Salva as alterações na tabela

# Registra valores nas colunas da tabela
# CUIDADO: sql injection
cursor.execute(
    f'INSERT INTO {TABLE_NAME} (id, name, weight) '
    'VALUES (NULL, "Luiza", 5), (NULL, "Maria", 4)'
)
connection.commit() 


cursor.close()        # é fechado primeiro, depende do connection para existir
connection.close()    # é fechado depois, fecha a conexão geral