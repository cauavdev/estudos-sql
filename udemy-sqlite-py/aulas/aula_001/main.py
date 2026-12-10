# Aula: Criando meu primeiro arquivo do SQLite (db.sqlite3)
# Aula: Criando minha primeira tabela no SQLite3 (DBeaver)
# Aula: Inserindo Valores (INSERT INTO), DELETE sem WHERE e zerando a sqlite_sequence
# Aula: Usando placeholders para maior segurança (bindings) no SQLite
# Aula: executemany - Inserindo vários valores com placeholders no SQLite
# Aula: SELECT do SQL com fetch no SQLite3 do Python
# Aula: O que é CRUD + DELETE com e sem WHERE no SQLite3 do Python
# Aula: UPDATE no SQLite com Python


import sqlite3
from pathlib import Path


ROOT_DIR = Path(__file__).parent  # pasta onde está esse arquivo .py
DB_NAME = 'db.sqlite3'            # nomeia o banco a ser criado
DB_FILE = ROOT_DIR / DB_NAME      # monta um caminho pasta com o nome
TABLE_NAME = 'customers'

connection = sqlite3.connect(DB_FILE) # abre a conexão e cria o arquivo do banco se ele não existir
cursor = connection.cursor()   # permite o trabalho dentro da base de dados

# CRUD - Create Read   Update Delete
# SQL  - INSERT SELECT UPDATE DELETE


#CUIDADO: fazer delete sem where
cursor.execute(
    f'DELETE FROM {TABLE_NAME}'
)

# DELETE mais cuidadoso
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
sql = (
    f'INSERT INTO {TABLE_NAME} '
    '(name, weight) '
    'VALUES ' 
    '(:nome, :peso)'
)
# cursor.execute(sql, ['Joana', 4])
""" cursor.executemany(
    sql, 
    (
        ('Joana', 4), ('Luiz', 5)
    )
) """
cursor.execute(sql, {'nome': 'Sem nome', 'peso': 3})
cursor.executemany(sql, (
    {'nome': 'Joao', 'peso': 3},
    {'nome': 'Maria', 'peso': 2},
    {'nome': 'Helena', 'peso': 4},
    {'nome': 'Sem nome', 'peso': 5},

))
connection.commit() 

if __name__ == '__main__':
    print(sql)

    cursor.execute(
        f'DELETE FROM {TABLE_NAME} '
        'WHERE id = "3"'
    )
    cursor.execute(
        f'DELETE FROM {TABLE_NAME} '
        'WHERE id = 1'

    )
    connection.commit()

    cursor.execute(
        f'UPDATE {TABLE_NAME} '
        'SET name="Qualquer Valor", weight=67.89 '
        'WHERE id = 2'
    )
    connection.commit()

    cursor.execute(
        f'SELECT * FROM {TABLE_NAME}'
    )

    for row in cursor.fetchall():
        _id, name, weight = row
        print(_id, name, weight)

    cursor.close()        # é fechado primeiro, depende do connection para existir
    connection.close()    # é fechado depois, fecha a conexão geral