import os
from enum import Enum
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


# Задание 3: Окружения [cite: 179-182]
class Environment(str, Enum):
    DEVELOPMENT = "development"
    TESTING = "testing"
    PRODUCTION = "production"

class Settings(BaseSettings):
    # Задание 1: Базовая настройка [cite: 39-41]
    app_name: str = "UniMarket"
    app_version: str = "0.1.0"
    debug: bool = False
    
    # Задание 3: Поле окружения [cite: 239]
    environment: Environment = Environment.DEVELOPMENT

    # База данных [cite: 43-47]
    database_url: str = Field(..., description="PostgreSQL connection string")

    # Безопасность [cite: 49-54]
    secret_key: str = Field(..., min_length=32, description="Secret key for JWT")
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # CORS [cite: 56]
    allowed_origins: list[str] = ["http://localhost:3000"]

    # Задание 3: Свойства [cite: 186-191]
    @property
    def is_production(self) -> bool:
        return self.environment == Environment.PRODUCTION

    # Задание 2: Валидация базы данных [cite: 206-211, 233]
    @field_validator("database_url")
    @classmethod
    def validate_database_url(cls, v: str) -> str:
        allowed_schemes = ["sqlite", "postgresql"]
        if not any(v.startswith(f"{scheme}:") for scheme in allowed_schemes):
            raise ValueError(f"DATABASE_URL должен начинаться с: {', '.join(allowed_schemes)}")
        return v

    # Задание 2: Валидация ключа [cite: 214-220, 234]
    @field_validator("secret_key")
    @classmethod
    def validate_secret_key(cls, v: str) -> str:
        if v in ["change-me", "secret"]:
            raise ValueError("SECRET_KEY слишком простой! Используйте безопасный ключ.")
        return v

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )

settings = Settings()