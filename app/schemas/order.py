from pydantic import BaseModel
from typing import List, Optional
from decimal import Decimal
from app.models.order import OrderStatus
from app.schemas.product import ProductResponse

class OrderItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    unit_price: Decimal
    product: Optional[ProductResponse] = None

    model_config = {"from_attributes": True}

class OrderResponse(BaseModel):
    id: int
    user_id: int
    status: OrderStatus
    total_price: Decimal
    payment_reference: Optional[str] = None
    items: List[OrderItemResponse] = []

    model_config = {"from_attributes": True}

class OrderStatusUpdate(BaseModel):
    status: OrderStatus