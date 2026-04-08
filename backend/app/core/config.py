from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    APP_NAME: str = "Tinnova Veículos API"
    APP_VERSION: str = "1.0.0"

    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    DATABASE_URL: str = "sqlite:///./veiculos.db"

    REDIS_URL: str = "redis://localhost:6379/0"
    USD_CACHE_TTL: int = 300

    AWESOME_API_URL: str = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
    FRANKFURTER_API_URL: str = "https://api.frankfurter.app/latest?from=USD&to=BRL"

    class Config:
        env_file = ".env"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
