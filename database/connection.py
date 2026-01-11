import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

host = os.getenv("DB_HOST")
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
port = int(os.getenv("DB_PORT"))
database = os.getenv("DB_NAME")

# Função para criar o banco de dados 'api_rest' se ele não existir
def create_database():
    try:
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            port=port
            )

        cursor = connection.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS api_rest")

    except mysql.connector.Error as e:
        raise Exception(f"Erro ao criar banco de dados: {e}")
    
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

# Função para obter a conexão com o banco de dados
def get_connection():
    try:
        return mysql.connector.connect(
        host=host,
        user=user,
        password=password,
        database=database,
        port=port
        )

    except mysql.connector.Error as e:
        raise Exception(f"Erro ao conectar no banco: {e}")
    