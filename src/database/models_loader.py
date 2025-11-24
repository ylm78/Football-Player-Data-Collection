"""Load all models once to avoid re-import issues."""
import sys
from pathlib import Path

# Setup path
project_root = Path(__file__).parent.parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

# Flag to track if models are already loaded
_models_loaded = False
_models_cache = {}


def load_models():
    """Load all models once."""
    global _models_loaded, _models_cache
    
    if _models_loaded:
        return _models_cache
    
    # Import all models to register them with SQLAlchemy
    try:
        from models.base import Base  # noqa: F401
        from models.league import League  # noqa: F401
        from models.match import Match  # noqa: F401
        from models.player import Player  # noqa: F401
        from models.season import Season  # noqa: F401
        from models.statistics import PlayerSeasonStats, PlayerStatistics  # noqa: F401
        from models.team import Team  # noqa: F401
        
        # Cache the models
        _models_cache = {
            "Player": Player,
            "Team": Team,
            "League": League,
            "Match": Match,
            "Season": Season,
            "PlayerSeasonStats": PlayerSeasonStats,
            "PlayerStatistics": PlayerStatistics,
        }
        
        _models_loaded = True
        return _models_cache
    except Exception as e:
        import traceback
        print(f"Error loading models: {e}")
        traceback.print_exc()
        raise


# Auto-load on import
_models_cache = load_models()

# Export models for use (use cached versions)
Player = _models_cache.get("Player")
Team = _models_cache.get("Team")
League = _models_cache.get("League")
Match = _models_cache.get("Match")
Season = _models_cache.get("Season")
PlayerSeasonStats = _models_cache.get("PlayerSeasonStats")
PlayerStatistics = _models_cache.get("PlayerStatistics")

__all__ = ["Player", "Team", "League", "Match", "Season", "PlayerSeasonStats", "PlayerStatistics"]

