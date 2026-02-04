from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    """
    # Database settings
    database_url: str
    db_echo: bool = False  # Set to True to see SQL queries in logs

    # API settings
    api_v1_prefix: str = "/api/v1"
    debug: bool = False
    project_name: str = "Todo API"
    version: str = "0.1.0"
    allowed_hosts: str = "*"  # In production, specify allowed hosts

    # Security settings
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # Better Auth settings
    better_auth_secret: Optional[str] = None

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Create a settings instance
settings = Settings()