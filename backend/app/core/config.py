from functools import lru_cache
from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "CS-ERP"
    app_env: str = "development"
    api_prefix: str = "/api/v1"
    database_url: str = "sqlite:///./cs_erp_dev.db"
    cors_origins: str = "http://localhost:5173"
    secret_key: str = "desenvolvimento-apenas-altere-esta-chave"
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = 20

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @model_validator(mode="after")
    def validate_production_secrets(self):
        if self.app_env == "production" and (self.secret_key == "desenvolvimento-apenas-altere-esta-chave" or len(self.secret_key) < 32):
            raise ValueError("Defina SECRET_KEY forte (mínimo 32 caracteres) em produção")
        return self

    @property
    def allowed_origins(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

@lru_cache
def get_settings() -> Settings:
    return Settings()

settings = get_settings()
