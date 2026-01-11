from database.connection import get_connection

# Função para criar um novo produto no banco de dados
def create_product(product):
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
    cursor.close()
    connection.close()

# Função para buscar produtos
def get_product(product_id: int = None):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    if product_id is None:
        cursor.execute("SELECT * FROM vendas")
        product = cursor.fetchall()
    else:
        cursor.execute(
            "SELECT * FROM vendas WHERE id = %s",
            (product_id,) 
        )
        product = cursor.fetchone()

    cursor.close()
    connection.close()
    return product

# Função para atualizar um produto existente
def update_product(product_id: int, product):
    connection = get_connection()
    cursor = connection.cursor()

    sql = """
        UPDATE vendas
        SET name=%s, description=%s, price=%s, stock=%s
        WHERE id=%s
    """

    cursor.execute(
        sql,
        (product.name, product.description, product.price, product.stock, product_id)
    )

    connection.commit()
    updated = cursor.rowcount
    cursor.close()
    connection.close()

    return updated > 0

# Função para deletar um produto pelo id
def delete_product(product_id: int):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM vendas WHERE id = %s",
        (product_id,))

    connection.commit()
    deleted = cursor.rowcount
    cursor.close()
    connection.close()

    return deleted > 0
