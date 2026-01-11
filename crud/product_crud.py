import mysql.connector
from database.connection import get_connection

# Função para criar um novo produto no banco de dados
def create_product(product):
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        sql = """
            INSERT INTO vendas (name, description, price, stock)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(sql, (
            product.name,
            product.description,
            product.price,
            product.stock
        ))

        connection.commit()

    except mysql.connector.Error as e:
        if connection:
            connection.rollback()
        raise Exception(f"Erro ao criar produto: {e}")

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
    
# Função para buscar produtos
def get_product(product_id: int = None):
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        if product_id is None:
            cursor.execute("SELECT * FROM vendas")
            return cursor.fetchall()
        else:
            cursor.execute(
                "SELECT * FROM vendas WHERE id = %s",
                (product_id,)
            )
            return cursor.fetchone()

    except mysql.connector.Error as e:
        raise Exception(f"Erro ao buscar produto(s): {e}")

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

# Função para atualizar um produto existente
def update_product(product_id: int, product):
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("SELECT * FROM vendas WHERE id = %s", (product_id,))
        current = cursor.fetchone()
        if not current:
            return False

        name = product.name if product.name is not None else current['name']
        description = product.description if product.description is not None else current['description']
        price = product.price if product.price is not None else current['price']
        stock = product.stock if product.stock is not None else current['stock']

        sql = """
            UPDATE vendas
            SET name=%s, description=%s, price=%s, stock=%s
            WHERE id=%s
        """

        cursor.execute(sql, (
            name,
            description,
            price,
            stock,
            product_id
        ))

        connection.commit()
        return cursor.rowcount > 0

    except mysql.connector.Error as e:
        if connection:
            connection.rollback()
        raise Exception(f"Erro ao atualizar produto: {e}")

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

# Função para deletar um produto pelo id
def delete_product(product_id: int):
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM vendas WHERE id = %s",
            (product_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    except mysql.connector.Error as e:
        if connection:
            connection.rollback()
        raise Exception(f"Erro ao deletar produto: {e}")

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
