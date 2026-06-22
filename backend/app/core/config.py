from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# Ищем .env начиная от текущей папки вверх
_BASE_DIR = Path(__file__).resolve().parents[3]  # GoalOS/


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(_BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    DATABASE_URL: str

    APP_TITLE: str = "GoalOS API"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = False


settings = Settings()
