"""Application configuration via environment variables.

Uses pydantic-settings to load and validate config from .env file.
This is the single source of truth for all app settings.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # App
    app_name: str = "FastAPI Boilerplate"
    app_version: str = "1.0.0"
    app_env: str = "development"
    app_debug: bool = True

    # Database
    database_url: str = "sqlite:///./app.db"


settings = Settings()
