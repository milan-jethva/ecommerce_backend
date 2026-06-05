from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from core.config import settings

engine = create_engine(settings.DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False,autoCommit = False , bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
