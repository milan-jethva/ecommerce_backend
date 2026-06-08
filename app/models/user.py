from sqlalchemy import Column,String,Integer,Enum,Boolean
from app.db.base import Base
import enum
from sqlalchemy.orm import relationship


class UserRole(str,enum.Enum):
    customer ="customer"
    admin = "admin"


class User(Base):
    __tablename__ ="users"
    email = Column(String , unique= True ,nullable= False ,index=True)
    username = Column(String, unique=True, nullable=False, index=True)
    password = Column(String, nullable=False)
    role = Column(Enum(UserRole), default=UserRole.customer)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    cart = relationship("Cart", back_populates="user", uselist=False)
    orders = relationship("Order", back_populates="user")
