"""Database session configuration."""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from config.settings import settings

# Create database engine
engine = create_engine(
    settings.database_url,
    echo=settings.debug,
    pool_pre_ping=True,  # Verify connections before using
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
