from fastapi import FastAPI
from routers.product_router import router as products_router

# Cria a aplicação FastAPI
app = FastAPI()

# Endpoint raiz para verificar se a API está funcionando
@app.get('/')
def home():
    return {"message": "API funcionando com sucesso!"}

# Inclui o roteador de produtos na aplicação
app.include_router(products_router)
