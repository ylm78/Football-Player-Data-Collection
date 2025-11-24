"""Players API routes (JSON only)."""
import sys
from pathlib import Path

# Setup path
project_root = Path(__file__).parent.parent.parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from fastapi import APIRouter
from sqlalchemy import desc

router = APIRouter()


@router.get("/top")
async def get_top_players(limit: int = 50):
    """Get top N players by market value."""
    # Ensure models are loaded
    from src.database.models_loader import Player, Team  # noqa: F401
    
    from src.database.session import SessionLocal

    db = SessionLocal()
    try:
        # Get top players by market value (descending)
        # Only include players with a market value
        players = (
            db.query(Player)
            .join(Team, Player.team_id == Team.id, isouter=True)
            .filter(Player.market_value.isnot(None))
            .order_by(desc(Player.market_value))
            .limit(limit)
            .all()
        )
        
        total_with_value = db.query(Player).filter(Player.market_value.isnot(None)).count()
        total_players = db.query(Player).count()

        return {
            "players": [
                {
                    "id": p.id,
                    "name": p.name,
                    "position": p.position,
                    "team_id": p.team_id,
                    "team_name": p.team.name if p.team else None,
                    "team_short_name": p.team.short_name if p.team else None,
                    "nationality": p.nationality,
                    "market_value": float(p.market_value) if p.market_value else None,
                    "date_of_birth": p.date_of_birth.isoformat() if p.date_of_birth else None,
                    "shirt_number": p.shirt_number,
                }
                for p in players
            ],
            "total": total_players,
            "total_with_value": total_with_value,
            "limit": limit,
            "offset": 0,
        }
    finally:
        db.close()


@router.get("/list")
async def list_players(
    limit: int = 100, 
    offset: int = 0,
    sort_by: str = "name",
    order: str = "asc",
    team_filter: str = None,
    position_filter: str = None,
):
    """List all players with pagination, sorting and filtering."""
    # Ensure models are loaded
    from src.database.models_loader import Player, Team  # noqa: F401
    
    from src.database.session import SessionLocal
    from sqlalchemy import asc, desc

    db = SessionLocal()
    try:
        # Build query
        query = db.query(Player).join(Team, Player.team_id == Team.id, isouter=True)
        
        # Apply filters
        if team_filter:
            query = query.filter(Team.name.ilike(f"%{team_filter}%"))
        
        if position_filter:
            query = query.filter(Player.position.ilike(f"%{position_filter}%"))
        
        # Apply sorting
        sort_column = None
        if sort_by == "name":
            sort_column = Player.name
        elif sort_by == "team":
            sort_column = Team.name
        elif sort_by == "position":
            sort_column = Player.position
        elif sort_by == "nationality":
            sort_column = Player.nationality
        elif sort_by == "shirt_number":
            sort_column = Player.shirt_number
        elif sort_by == "date_of_birth":
            sort_column = Player.date_of_birth
        else:
            sort_column = Player.name
        
        if order.lower() == "desc":
            query = query.order_by(desc(sort_column))
        else:
            query = query.order_by(asc(sort_column))
        
        # Get total count
        total = query.count()
        
        # Apply pagination
        players = query.offset(offset).limit(limit).all()

        return {
            "players": [
                {
                    "id": p.id,
                    "name": p.name,
                    "position": p.position,
                    "team_id": p.team_id,
                    "team_name": p.team.name if p.team else None,
                    "team_short_name": p.team.short_name if p.team else None,
                    "nationality": p.nationality,
                    "date_of_birth": p.date_of_birth.isoformat() if p.date_of_birth else None,
                    "shirt_number": p.shirt_number,
                    "age": (2025 - p.date_of_birth.year) if p.date_of_birth else None,
                }
                for p in players
            ],
            "total": total,
            "limit": limit,
            "offset": offset,
            "sort_by": sort_by,
            "order": order,
        }
    finally:
        db.close()


@router.get("/teams")
async def get_teams():
    """Get all teams for filters."""
    from src.database.models_loader import Team  # noqa: F401
    
    from src.database.session import SessionLocal

    db = SessionLocal()
    try:
        teams = db.query(Team).order_by(Team.name).all()
        
        return {
            "teams": [
                {
                    "id": t.id,
                    "name": t.name,
                    "short_name": t.short_name,
                }
                for t in teams
            ],
            "total": len(teams),
        }
    finally:
        db.close()

