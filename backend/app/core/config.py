from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Adonis"
    environment: str = "development"

    ollama_url: str = "http://127.0.0.1:11434"
    model: str = "qwen3:4b"

    api_token: str

    
    database_path: Path = Path.home() / ".local/share/adonis/adonis.db"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="ADONIS_",
        extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
