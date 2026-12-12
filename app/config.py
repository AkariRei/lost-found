from functools import lru_cache

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import make_url


def postgres_url(value: str) -> str:
    if make_url(value).drivername != "postgresql+psycopg":
        raise ValueError("Use a postgresql+psycopg:// database URL")
    return value


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", hide_input_in_errors=True)

    database_url: str
    test_database_url: str | None = None
    jwt_secret: SecretStr = Field(min_length=32)
    access_token_minutes: int = Field(default=120, ge=5, le=1440)


@lru_cache
def get_settings() -> Settings:
    return Settings()
