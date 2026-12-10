import sqlite3
from main import DB_FILE, TABLE_NAME

connection = sqlite3.connect(DB_FILE) # abre a conexão e cria o arquivo do banco se ele não existir
cursor = connection.cursor()   # permite o trabalho dentro da base de dados

cursor.execute(
    f'SELECT * FROM {TABLE_NAME}'
)

for row in cursor.fetchall():
    _id, name, weight = row
    print(_id, name, weight)

print()

cursor.execute(
    f'SELECT * FROM {TABLE_NAME} '
    'WHERE id = "3"'

)

row = cursor.fetchone()
_id, name, weight = row
print(row)

""" for row in cursor.fetchall():
    _id, name, weight = row
    print(_id, name, weight) """

cursor.close()        # é fechado primeiro, depende do connection para existir
connection.close()    # é fechado depois, fecha a conexão geral