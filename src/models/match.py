"""Match model."""
from sqlalchemy import Column, Date, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from models.base import BaseModel


class Match(BaseModel):
    """Match model."""

    __tablename__ = "matches"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    season_id = Column(Integer, ForeignKey("seasons.id"), nullable=True, index=True)
    league_id = Column(Integer, ForeignKey("leagues.id"), nullable=True, index=True)
    home_team_id = Column(Integer, ForeignKey("teams.id"), nullable=False, index=True)
    away_team_id = Column(Integer, ForeignKey("teams.id"), nullable=False, index=True)
    match_date = Column(Date, nullable=False, index=True)
    home_score = Column(Integer, nullable=True)
    away_score = Column(Integer, nullable=True)
    api_match_id = Column(Integer, unique=True, nullable=True, index=True)  # ID from external API
    status = Column(String(50), nullable=True)  # "FINISHED", "SCHEDULED", etc.

    # Relationships
    season = relationship("Season", backref="matches")
    league = relationship("League", backref="matches")
    home_team = relationship("Team", foreign_keys=[home_team_id], backref="home_matches")
    away_team = relationship("Team", foreign_keys=[away_team_id], backref="away_matches")

    def __repr__(self):
        return f"<Match(id={self.id}, home={self.home_team_id} vs away={self.away_team_id})>"

