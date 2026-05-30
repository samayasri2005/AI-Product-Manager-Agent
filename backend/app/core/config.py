from functools import lru_cache

from pydantic import AnyHttpUrl, Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Startup Builder Agent"
    app_env: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    backend_cors_origins: list[AnyHttpUrl] | list[str] = Field(default_factory=lambda: ["http://localhost:5173"])

    google_api_key: str | None = None
    gemini_model: str = "gemini-2.5-flash"

    database_url: str = "postgresql+asyncpg://startup:startup@localhost:5432/startup_builder"
    redis_url: str | None = None

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @field_validator("backend_cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, value):
        if isinstance(value, str):
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()
