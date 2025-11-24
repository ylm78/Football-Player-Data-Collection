"""Pydantic schemas for API responses."""

from datetime import date
from typing import Optional

from pydantic import BaseModel


class PlayerBase(BaseModel):
    """Base player schema."""

    name: str
    position: Optional[str] = None
    nationality: Optional[str] = None
    date_of_birth: Optional[date] = None


class PlayerResponse(PlayerBase):
    """Player response schema."""

    id: int
    team_id: Optional[int] = None
    team_name: Optional[str] = None

    class Config:
        """Pydantic config."""

        from_attributes = True


class PlayerStatistics(BaseModel):
    """Player statistics schema."""

    goals: int = 0
    assists: int = 0
    yellow_cards: int = 0
    red_cards: int = 0
    shots_on_target: int = 0
    minutes_played: int = 0
    matches_played: int = 0
    danger_score: Optional[float] = None


class PlayerDetail(PlayerResponse):
    """Player detail with statistics."""

    statistics: Optional[PlayerStatistics] = None


class TeamBase(BaseModel):
    """Base team schema."""

    name: str
    short_name: Optional[str] = None


class TeamResponse(TeamBase):
    """Team response schema."""

    id: int
    league_id: Optional[int] = None
    league_name: Optional[str] = None

    class Config:
        """Pydantic config."""

        from_attributes = True


class TopPlayersResponse(BaseModel):
    """Top players response schema."""

    players: list[PlayerDetail]
    total: int
    limit: int
    offset: int

