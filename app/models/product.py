import enum
from sqlalchemy import Column, String, Text, Numeric, Integer, Boolean, Enum as SAEnum, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class Product(Base):
    __tablename__ = "products"

    name = Column(String, nullable=False, index=True)
    description = Column(Text, nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    stock = Column(Integer, default=0)
    is_available = Column(Boolean, default=True)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=True)
    
    cart_items = relationship("CartItem", back_populates="product")
    category = relationship("Category", back_populates="products")
    order_items = relationship("OrderItem", back_populates="product")