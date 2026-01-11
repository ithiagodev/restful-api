from fastapi import APIRouter, HTTPException, status
from typing import List
from schemas.product import ProductCreate, ProductResponse, ProductUpdate, ProductDelete
from crud.product_crud import create_product, get_product, update_product, delete_product

router = APIRouter(prefix='/products', tags=['Products'])

# Endpoint para criar um novo produto (POST)
@router.post('/', status_code=status.HTTP_201_CREATED)
def post_product(product: ProductCreate):
    create_product(product)
    return {"message": "Produto criado com sucesso!"}

# Endpoint para listar todos os produtos (GET)
@router.get('/', response_model=List[ProductResponse])
def get_product_all():
    return get_product()

# Endpoint para obter um produto pelo ID (GET)
@router.get('/{product_id}', response_model=ProductResponse)
def get_product_id(product_id: int):
    product = get_product(product_id)

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado."
        )

    return product

# Endpoint para atualizar um produto pelo ID (PUT)
@router.put('/{product_id}')
def update(product_id: int, product: ProductUpdate):
    updated = update_product(product_id, product)

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.")

    return {"message": "Produto atualizado com sucesso!"}

# Endpoint para deletar um produto pelo ID (DELETE)
@router.delete('/{product_id}', response_model=ProductDelete)
def delete(product_id: int):
    deleted = delete_product(product_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.")

    return {"message": "Produto removido com sucesso!"} 
