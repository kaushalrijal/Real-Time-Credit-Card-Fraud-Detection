"""Centralised application settings and secret management."""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import AnyUrl, BaseModel, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

_PROJECT_ROOT = Path(__file__).resolve().parents[2]
_DEFAULT_ENV_FILES = (
    _PROJECT_ROOT / ".env",
    _PROJECT_ROOT / ".env.local",
)

class RedisConfig(BaseModel):
    url: str = Field(default="redis://localhost:6379")

class LlmConfig(BaseModel):
    api_key: SecretStr | None = None
    model: str = "gpt-4o-mini"
    base_url: str | None = None  # optional (e.g., Groq-compatible)


class EmailConfig(BaseModel):
    enabled: bool = False
    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587
    username: str | None = None
    password: SecretStr | None = None
    from_address: str | None = None
    to_address: str | None = None

def _env_files() -> tuple[str, ...]:
    """Return env files that should be loaded, keeping declared precedence."""
    existing = tuple(str(path) for path in _DEFAULT_ENV_FILES if path.exists())
    if existing:
        return existing
    # Fall back to declared ordering so newly created files are still picked up.
    return tuple(str(path) for path in _DEFAULT_ENV_FILES)


class AppConfig(BaseModel):
    """General application configuration."""

    name: str = "Real-Time Credit Card Fraud Detection"
    environment: Literal["local", "dev", "staging", "prod", "test"] = "local"
    log_level: Literal["CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG", "NOTSET"] = "INFO"
    debug: bool = False


class DatabaseConfig(BaseModel):
    """Database connection settings."""

    url: SecretStr | None = Field(
        default=None,
        description="SQLAlchemy-style connection string, e.g. postgres://user:pass@host:5432/db",
    )
    pool_size: int = 5


class MlflowConfig(BaseModel):
    """Experiment tracking settings."""

    tracking_uri: AnyUrl | None = Field(default=None, description="MLflow tracking server URI")
    experiment_name: str | None = None


class Settings(BaseSettings):
    """Application settings loaded from env variables, .env files, or secret mounts."""

    app: AppConfig = AppConfig()
    database: DatabaseConfig = DatabaseConfig()
    mlflow: MlflowConfig = MlflowConfig()

    aws_access_key_id: SecretStr | None = None
    aws_secret_access_key: SecretStr | None = None
    aws_region: str | None = None

    model_config = SettingsConfigDict(
        env_file=_env_files(),
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
        secrets_dir=_PROJECT_ROOT / "secrets",
        case_sensitive=False,
        extra="ignore",
    )

    redis: RedisConfig = RedisConfig()
    llm: LlmConfig = LlmConfig()
    email: EmailConfig = EmailConfig()

@lru_cache
def get_settings() -> Settings:
    """Instantiate the settings object once per process."""

    return Settings()
