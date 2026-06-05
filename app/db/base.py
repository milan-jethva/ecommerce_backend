from sqlalchemy.orm import declarative_base,DeclarativeBase
from sqlalchemy import Column,String,Integer,DateTime,Boolean
from datetime import datetime

class Base(DeclarativeBase):
    id = Column(Integer,primary_key=True , index=True)
    created_at = Column(DateTime, default=datetime.now())
    updated_at = Column(DateTime, default=datetime.now(), onupdate=datetime.now())
    is_deleted = Column(Boolean, default=False)