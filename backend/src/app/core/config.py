from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str
    cors_allowed_origins: list[str]

def get_settings() -> Settings:
    """Return settings class."""
    return Settings(
        DATABASE_URL = "postgresql+psycopg://postgres:admin@localhost:5432/postgres",
        cors_allowed_origins = ["http://localhost:3000"],
    )
