from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL :str
    SECRET_KEY :str
    ALGORITHM:str
    ACCESS_TOKEN_EXPIRE_MINUTES:int
    PAYSTACK_SECRET_KEY: str
    REDIS_URL: str

    class Config:
        env_file = ".env"

settings = Settings()