"""Team model."""
from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from models.base import BaseModel


class Team(BaseModel):
    """Team model."""

    __tablename__ = "teams"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    short_name = Column(String(50), nullable=True)
    league_id = Column(Integer, ForeignKey("leagues.id"), nullable=True, index=True)
    api_team_id = Column(Integer, unique=True, nullable=True, index=True)  # ID from external API
    tla = Column(String(10), nullable=True)  # Three letter abbreviation

    # Relationships
    league = relationship("League", backref="teams")

    def __repr__(self):
        return f"<Team(id={self.id}, name='{self.name}')>"

