"""League model."""
from sqlalchemy import Column, Integer, String

from models.base import BaseModel


class League(BaseModel):
    """League model."""

    __tablename__ = "leagues"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)  # "Premier League"
    country = Column(String(100), nullable=True)
    api_league_id = Column(Integer, unique=True, nullable=True, index=True)  # ID from external API
    code = Column(String(10), nullable=True)  # "PL", "BL1", etc.

    def __repr__(self):
        return f"<League(id={self.id}, name='{self.name}')>"

