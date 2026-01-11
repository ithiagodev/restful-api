# **API RESTful desenvolvida com FastAPI e MySQL**

A **API RESTful de Produtos** foi desenvolvida em **Python** utilizando o **FastAPI**, permitindo **criar, listar, atualizar e remover produtos** por meio de endpoints HTTP seguindo boas práticas de APIs REST.

Os dados são persistidos em um banco de dados **MySQL**, com acesso seguro via variáveis de ambiente (`.env`).
O projeto é organizado em camadas (**router, schema, crud e database**), sendo ideal para estudos, portfólio e base para projetos maiores.

---

## **Funcionalidades**

* Criar novos produtos
* Listar todos os produtos
* Buscar produto por ID
* Atualizar produtos existentes
* Remover produtos
* Validações automáticas com Pydantic
* Tratamento de erros

---

## **Tecnologias Utilizadas**

* **Python 3.10+**
* **FastAPI**
* **Uvicorn**
* **MySQL**
* **mysql-connector-python**
* **Pydantic**
* **python-dotenv**

---

## **Requisitos**

Antes de executar o projeto, certifique-se de ter instalado:

* Python 3.10 ou superior
* MySQL Server
* pip

---

## **Instalação das Dependências**

Crie um ambiente virtual (opcional, mas recomendado) e instale as dependências:

```bash
pip install fastapi uvicorn mysql-connector-python python-dotenv
```

---

## **Configuração do Ambiente**

Crie um arquivo `.env` na raiz do projeto com o seguinte conteúdo:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=
DB_PORT=3306
DB_NAME=api_rest
```

> Ajuste os valores conforme sua configuração local do MySQL.

---

## **Estrutura do Projeto**

```
api-rest/
├── main.py
├── database/
│   └── connection.py
├── models/
│   └── create_tables.py
├── schemas/
│   └── product.py
├── crud/
│   └── product_crud.py
├── routers/
│   └── product_router.py
├── .env
└── README.md
```

---

## **Descrição das Pastas e Arquivos**

### **`main.py`**

Arquivo principal da aplicação.
Responsável por criar a instância do FastAPI e registrar os routers.

---

### **`database/connection.py`**

Responsável pela conexão com o banco de dados MySQL.

Funções:

* `create_database()` → Cria o banco de dados caso não exista
* `get_connection()` → Retorna uma conexão ativa com o banco

---

### **`models/create_tables.py`**

Responsável por criar a tabela de produtos automaticamente.

Função:

* `create_table()` → Cria a tabela `vendas` caso não exista

---

### **`schemas/product.py`**

Define os schemas Pydantic usados na API:

* `ProductCreate` → Criação de produto (POST)
* `ProductResponse` → Resposta da API (GET)
* `ProductUpdate` → Atualização de produto (PUT)

---

### **`crud/product_crud.py`**

Camada de acesso ao banco de dados.

Funções:

* `create_product()`
* `get_product()`
* `update_product()`
* `delete_product()`

Todas as funções possuem tratamento de erro e controle de transação.

---

### **`routers/product_router.py`**

Define as rotas HTTP da API.

Endpoints disponíveis:

* `POST /products`
* `GET /products`
* `GET /products/{id}`
* `PUT /products/{id}`
* `DELETE /products/{id}`

---

## **Estrutura da Tabela**

A tabela `vendas` é criada automaticamente com a seguinte estrutura:

```sql
CREATE TABLE vendas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description VARCHAR(255),
    price DECIMAL(10,2) NOT NULL,
    stock INT NOT NULL
);
```

---

## **Como Executar o Projeto**

1. Crie o banco e a tabela:

```bash
python models/create_tables.py
```

2. Inicie a API:

```bash
uvicorn main:app --reload
```

3. Acesse a aplicação em:

```
http://127.0.0.1:8000
```

---

## **Documentação da API (Swagger)**

Após iniciar a aplicação, acesse:

```
http://127.0.0.1:8000/docs
```

A interface Swagger permite:

* Testar os endpoints
* Visualizar schemas
* Enviar requisições diretamente pelo navegador

---

## **Exemplos de Requisições**

### **Criar Produto**

```
POST /products
```

Body:

```json
{
  "name": "Mouse",
  "description": "Mouse gamer",
  "price": 199.99,
  "stock": 10
}
```

---

### **Listar Produtos**

```
GET /products
```

---

### **Buscar Produto por ID**

```
GET /products/1
```

---

### **Atualizar Produto**

```
PUT /products/1
```

---

### **Remover Produto**

```
DELETE /products/1
```

---

## **Validações Implementadas**

* Nome com tamanho mínimo
* Preço maior que zero
* Estoque não pode ser negativo
* ID deve existir para atualização ou remoção

---

## **Considerações Finais**

Este projeto segue boas práticas de desenvolvimento backend com **FastAPI**, separação de responsabilidades e organização em camadas.