"""Analytics API routes."""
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
async def analytics_page(request: Request):
    """Analytics dashboard page."""
    return render_template("analytics.html", request)


@router.get("/statistics")
async def get_statistics():
    """Get global statistics."""
    # Ensure models are loaded
    from src.database.models_loader import Player, Team  # noqa: F401
    
    from src.database.session import SessionLocal
    from src.database.manager import DatabaseManager

    db = SessionLocal()
    try:
        manager = DatabaseManager(db)
        stats = manager.get_statistics()
        return stats
    finally:
        db.close()


@router.get("/danger-score")
async def get_danger_score_ranking(limit: int = 50):
    """Get players ranked by danger score."""
    # TODO: Implement when models are created (Sprint 1)
    return {
        "players": [],
        "total": 0,
        "limit": limit,
        "message": "Data collection not yet implemented. This will be available after Sprint 2."
    }


@router.get("/standings")
async def get_standings():
    """Get Premier League standings/table."""
    from src.database.models_loader import Team, Match  # noqa: F401
    from src.database.session import SessionLocal
    from sqlalchemy import func, case
    from datetime import datetime
    
    db = SessionLocal()
    try:
        # Get all teams
        teams = db.query(Team).all()
        
        # Calculate standings for each team
        standings = []
        
        for team in teams:
            # Get all matches for this team (as home or away)
            home_matches = db.query(Match).filter(
                Match.home_team_id == team.id,
                Match.home_score.isnot(None),
                Match.away_score.isnot(None)
            ).all()
            
            away_matches = db.query(Match).filter(
                Match.away_team_id == team.id,
                Match.home_score.isnot(None),
                Match.away_score.isnot(None)
            ).all()
            
            # Initialize stats
            played = 0
            wins = 0
            draws = 0
            losses = 0
            goals_for = 0
            goals_against = 0
            points = 0
            
            # Process home matches
            for match in home_matches:
                played += 1
                goals_for += match.home_score or 0
                goals_against += match.away_score or 0
                
                if match.home_score > match.away_score:
                    wins += 1
                    points += 3
                elif match.home_score == match.away_score:
                    draws += 1
                    points += 1
                else:
                    losses += 1
            
            # Process away matches
            for match in away_matches:
                played += 1
                goals_for += match.away_score or 0
                goals_against += match.home_score or 0
                
                if match.away_score > match.home_score:
                    wins += 1
                    points += 3
                elif match.away_score == match.home_score:
                    draws += 1
                    points += 1
                else:
                    losses += 1
            
            goal_difference = goals_for - goals_against
            
            standings.append({
                "position": 0,  # Will be set after sorting
                "team_id": team.id,
                "team_name": team.name,
                "team_short_name": team.short_name or team.name,
                "played": played,
                "wins": wins,
                "draws": draws,
                "losses": losses,
                "goals_for": goals_for,
                "goals_against": goals_against,
                "goal_difference": goal_difference,
                "points": points,
            })
        
        # Sort by points (desc), then goal difference (desc), then goals for (desc)
        standings.sort(key=lambda x: (-x["points"], -x["goal_difference"], -x["goals_for"]))
        
        # Set positions
        for i, standing in enumerate(standings, 1):
            standing["position"] = i
        
        return {
            "season": "2025/2026",
            "league": "Premier League",
            "last_updated": datetime.now().isoformat(),
            "standings": standings,
            "total_teams": len(standings),
        }
    finally:
        db.close()

