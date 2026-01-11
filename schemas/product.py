from pydantic import BaseModel, Field
from typing import Optional

# Modelo para criação de produto (usado no método POST)
class ProductCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100, description="Nome do produto")
    description: Optional[str] = Field(None, max_length=255, description="Descrição do produto")
    price: float = Field(..., gt=0, description="Preço do produto")
    stock: int = Field(..., ge=0, description="Quantidade em estoque")

# Modelo de resposta para produto (usado no método GET)
class ProductResponse(BaseModel):
    id: int
    name: str
    description: str | None
    price: float
    stock: int

    class Config:
        from_attributes = True 

# Modelo para atualização de produto (usado no método PUT)
class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = Field(None, max_length=255)
    price: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)

# Modelo para resposta de deleção de produto (usado no método DELETE)
class ProductDelete(BaseModel):
    message: str
    