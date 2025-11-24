"""Database manager for CRUD operations."""
import sys
from pathlib import Path
from typing import List, Optional

# Setup path
project_root = Path(__file__).parent.parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from sqlalchemy.orm import Session

# Import models only when needed to avoid circular imports
# from src.models.league import League
# from src.models.player import Player
# from src.models.season import Season
# from src.models.statistics import PlayerSeasonStats
# from src.models.team import Team


class DatabaseManager:
    """Database manager for CRUD operations."""

    def __init__(self, db: Session):
        """Initialize with database session."""
        self.db = db

    # Player operations
    def get_players(self, limit: int = 50, offset: int = 0):
        """Get all players with pagination."""
        from src.database.models_loader import Player
        return self.db.query(Player).offset(offset).limit(limit).all()

    def get_player_by_id(self, player_id: int):
        """Get player by ID."""
        from src.database.models_loader import Player
        return self.db.query(Player).filter(Player.id == player_id).first()

    def get_player_by_api_id(self, api_player_id: int):
        """Get player by API ID."""
        from src.database.models_loader import Player
        return self.db.query(Player).filter(Player.api_player_id == api_player_id).first()

    def create_player(self, player_data: dict):
        """Create a new player."""
        from src.database.models_loader import Player
        player = Player(**player_data)
        self.db.add(player)
        self.db.commit()
        self.db.refresh(player)
        return player

    def get_top_players(self, limit: int = 50):
        """Get top players by danger score."""
        from src.database.models_loader import Player
        # For now, return all players. Will be enhanced with danger_score calculation
        return self.db.query(Player).limit(limit).all()

    def count_players(self) -> int:
        """Count total players."""
        from src.database.models_loader import Player
        return self.db.query(Player).count()

    # Team operations
    def get_teams(self):
        """Get all teams."""
        from src.database.models_loader import Team
        return self.db.query(Team).all()

    def count_teams(self) -> int:
        """Count total teams."""
        from src.database.models_loader import Team
        return self.db.query(Team).count()

    # Statistics
    def get_statistics(self) -> dict:
        """Get global statistics."""
        from src.database.models_loader import Player
        from sqlalchemy import func
        
        total_players = self.count_players()
        total_teams = self.count_teams()
        
        # Calculate market value statistics
        players_with_value = self.db.query(Player).filter(
            Player.market_value.isnot(None),
            Player.market_value > 0
        ).count()
        
        total_market_value = self.db.query(func.sum(Player.market_value)).filter(
            Player.market_value.isnot(None),
            Player.market_value > 0
        ).scalar() or 0
        
        return {
            "total_players": total_players,
            "total_teams": total_teams,
            "total_matches": 0,  # TODO: implement when Match model is used
            "players_with_market_value": players_with_value,
            "total_market_value": float(total_market_value) if total_market_value else 0,
        }

