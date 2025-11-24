"""Configuration module for the Football Data Collection project."""

from pathlib import Path
from typing import Optional

from pydantic import field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Database
    database_url: Optional[str] = None
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "football_db"
    db_user: str = "user"
    db_password: str = "password"

    @model_validator(mode="after")
    def build_database_url(self):
        """Build database_url from components if not provided."""
        if not self.database_url:
            self.database_url = (
                f"postgresql://{self.db_user}:{self.db_password}"
                f"@{self.db_host}:{self.db_port}/{self.db_name}"
            )
        return self

    # API Configuration
    football_data_api_key: Optional[str] = None
    football_data_base_url: str = "https://api.football-data.org/v4"
    api_football_key: Optional[str] = None  # For RapidAPI API-Football
    api_football_base_url: str = "https://api-football-v1.p.rapidapi.com/v3"

    # Scheduler
    collection_interval_hours: int = 24
    collection_time: str = "02:00"

    # Logging
    log_level: str = "INFO"
    log_file: str = "logs/football_collector.log"

    # Application
    environment: str = "development"
    debug: bool = True
    web_port: int = 8078
    web_host: str = "0.0.0.0"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


# Global settings instance
settings = Settings()

# Ensure log directory exists
log_path = Path(settings.log_file)
log_path.parent.mkdir(parents=True, exist_ok=True)
