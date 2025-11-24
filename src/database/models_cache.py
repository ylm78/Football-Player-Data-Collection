"""Cache for model imports to avoid re-importing."""
# This module ensures models are imported only once
# Import all models here to register them with SQLAlchemy Base

import sys
from pathlib import Path

# Setup path
project_root = Path(__file__).parent.parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

# Import all models to register them
from models.base import Base  # noqa: F401
from models.league import League  # noqa: F401
from models.match import Match  # noqa: F401
from models.player import Player  # noqa: F401
from models.season import Season  # noqa: F401
from models.statistics import PlayerSeasonStats, PlayerStatistics  # noqa: F401
from models.team import Team  # noqa: F401

# Export for use in other modules
__all__ = ["Base", "League", "Match", "Player", "Season", "PlayerSeasonStats", "PlayerStatistics", "Team"]

