from sqlalchemy.orm import declarative_base
from sqlalchemy import Column,String,Integer,DateTime,Boolean
from datetime import datetime

class Base(declarative_base):
    id = Column(Integer,primary_key=True , index=True)
    created_at = Column(DateTime, default=datetime.now())
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_deleted = Column(Boolean, default=False)