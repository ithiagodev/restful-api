from database.connection import create_database, get_connection

# Função para criar a tabela 'vendas' no banco de dados, caso ela não exista
def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    sql = '''
        CREATE TABLE IF NOT EXISTS vendas (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        description VARCHAR(255),
        price DECIMAL(10,2) NOT NULL,
        stock INT NOT NULL)'''
    
    cursor.execute(sql)
    connection.commit()

    cursor.close()
    connection.close()

if __name__ == "__main__":
    create_database()
    create_table()