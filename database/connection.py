import mysql.connector

# Função para criar o banco de dados 'api_rest' se ele não existir
def create_database():
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        port=3310,
    )
    cursor = connection.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS api_rest")

    cursor.close()
    connection.close()

# Função para obter a conexão com o banco de dados
def get_connection():
    return mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    database='api_rest',
    port=3310)
