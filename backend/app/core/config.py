import os
from pydantic import BaseSettings
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-super-secret-jwt-key-change-in-prod")
    ALGORITHM: str = "HS256"

settings = Settings()

class Settings(BaseSettings):
    coingecko_api_url: str = "https://api.coingecko.com/api/v3"
    
    clickhouse_host: str = "77.95.203.66"
    clickhouse_port: int = 18123
    clickhouse_database: str = "crypto"
    clickhouse_user: str = "default"
    clickhouse_password: str = "12345"

    redis_host: str = "77.95.203.66"
    redis_port: int = 16379
    redis_password: str = "12345"
    

    class Config:
        env_file = ".env"

settings = Settings()