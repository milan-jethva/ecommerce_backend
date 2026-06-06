from pydantic import BaseModel
from typing import List, Optional
from app.schemas.product import ProductResponse

class CartItemCreate(BaseModel):
    product_id: int
    quantity: int = 1

class CartItemUpdate(BaseModel):
    quantity: int

class CartItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    product: Optional[ProductResponse] = None

    model_config = {"from_attributes": True}

class CartResponse(BaseModel):
    id: int
    user_id: int
    items: List[CartItemResponse] = []

    model_config = {"from_attributes": True}