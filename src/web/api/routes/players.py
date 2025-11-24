"""Players API routes."""
import sys
from pathlib import Path

# Setup path
project_root = Path(__file__).parent.parent.parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from jinja2 import Environment, FileSystemLoader

router = APIRouter()

# Templates
jinja_env = Environment(loader=FileSystemLoader("src/web/templates"))


def render_template(template_name: str, request: Request, **kwargs):
    """Render a Jinja2 template."""
    template = jinja_env.get_template(template_name)
    from fastapi.responses import HTMLResponse
    return HTMLResponse(template.render(request=request, **kwargs))


@router.get("/", response_class=HTMLResponse)
async def players_page(request: Request):
    """Players list page."""
    return render_template("players.html", request)


@router.get("/top", response_class=HTMLResponse)
async def top_players_page(request: Request):
    """Top players by market value page."""
    return render_template("top_players.html", request)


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
    from sqlalchemy import or_, asc, desc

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

