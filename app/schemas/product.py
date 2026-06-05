from pydantic import BaseModel
from typing import Optional
from decimal import Decimal

class CategoryCreate(BaseModel):
    name: str
    description: Optional[str] = None

class CategoryResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

    model_config = {"from_attributes": True}

class ProductCreate(BaseModel):
    name: str
    description: str
    price: Decimal
    stock: int = 0
    category_id: Optional[int] = None

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[Decimal] = None
    stock: Optional[int] = None
    is_available: Optional[bool] = None
    category_id: Optional[int] = None

class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    price: Decimal
    stock: int
    is_available: bool
    category_id: Optional[int] = None
    category: Optional[CategoryResponse] = None

    model_config = {"from_attributes": True}