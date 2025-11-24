"""Player statistics model."""
from sqlalchemy import Column, ForeignKey, Integer, Numeric
from sqlalchemy.orm import relationship

from models.base import BaseModel


class PlayerStatistics(BaseModel):
    """Player statistics for a match."""

    __tablename__ = "player_statistics"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    player_id = Column(Integer, ForeignKey("players.id"), nullable=False, index=True)
    match_id = Column(Integer, ForeignKey("matches.id"), nullable=False, index=True)
    goals = Column(Integer, default=0, nullable=False)
    assists = Column(Integer, default=0, nullable=False)
    yellow_cards = Column(Integer, default=0, nullable=False)
    red_cards = Column(Integer, default=0, nullable=False)
    shots_on_target = Column(Integer, default=0, nullable=False)
    minutes_played = Column(Integer, default=0, nullable=False)

    # Relationships
    player = relationship("Player", backref="statistics")
    match = relationship("Match", backref="player_statistics")

    def __repr__(self):
        return f"<PlayerStatistics(player_id={self.player_id}, match_id={self.match_id}, goals={self.goals})>"


class PlayerSeasonStats(BaseModel):
    """Aggregated player statistics for a season."""

    __tablename__ = "player_season_stats"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    player_id = Column(Integer, ForeignKey("players.id"), nullable=False, index=True)
    season_id = Column(Integer, ForeignKey("seasons.id"), nullable=False, index=True)
    total_goals = Column(Integer, default=0, nullable=False)
    total_assists = Column(Integer, default=0, nullable=False)
    total_yellow_cards = Column(Integer, default=0, nullable=False)
    total_red_cards = Column(Integer, default=0, nullable=False)
    total_shots_on_target = Column(Integer, default=0, nullable=False)
    total_minutes_played = Column(Integer, default=0, nullable=False)
    matches_played = Column(Integer, default=0, nullable=False)
    danger_score = Column(Numeric(10, 2), nullable=True, index=True)  # Calculated score

    # Relationships
    player = relationship("Player", backref="season_stats")
    season = relationship("Season", backref="player_season_stats")

    def __repr__(self):
        return f"<PlayerSeasonStats(player_id={self.player_id}, season_id={self.season_id}, goals={self.total_goals})>"

