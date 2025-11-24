"""Initialize the database schema."""

import sys
from pathlib import Path

# Add src directory to path
project_root = Path(__file__).parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from loguru import logger
from sqlalchemy import create_engine, text

from config.settings import settings


def init_database():
    """Create database and initialize schema."""
    logger.info("Initializing database...")

    # Create engine
    engine = create_engine(settings.database_url)

    # Test connection
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            logger.info("Database connection successful")
    except Exception as e:
        logger.error(f"Failed to connect to database: {e}")
        logger.info("Please ensure PostgreSQL is running and credentials are correct")
        return

    # Create tables using SQLAlchemy models
    try:
        # Import all models to register them
        from models.league import League  # noqa: F401
        from models.match import Match  # noqa: F401
        from models.player import Player  # noqa: F401
        from models.season import Season  # noqa: F401
        from models.statistics import PlayerSeasonStats, PlayerStatistics  # noqa: F401
        from models.team import Team  # noqa: F401
        
        from models import Base

        # Create all tables
        Base.metadata.create_all(bind=engine)
        logger.info("✅ Tables created successfully")
        logger.info("Created tables: seasons, leagues, teams, players, matches, player_statistics, player_season_stats")
    except Exception as e:
        logger.error(f"Failed to create tables: {e}")
        import traceback
        logger.error(traceback.format_exc())
        return

    logger.info("Database initialization complete")


if __name__ == "__main__":
    init_database()

