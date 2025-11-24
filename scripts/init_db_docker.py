"""Initialize database in Docker container."""
import sys
from pathlib import Path

# Add src directory to path
project_root = Path(__file__).parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from loguru import logger
from sqlalchemy import create_engine, text

# Use Docker connection
DATABASE_URL = "postgresql://user:password@localhost:5432/football_db"


def init_database():
    """Create database and initialize schema."""
    logger.info("Initializing database in Docker...")

    # Create engine
    engine = create_engine(DATABASE_URL)

    # Test connection
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            logger.info("✅ Database connection successful")
    except Exception as e:
        logger.error(f"Failed to connect to database: {e}")
        logger.info("Please ensure Docker PostgreSQL is running: docker-compose up -d postgres")
        return

    # Create tables using SQLAlchemy models
    try:
        from src.models import Base
        from src.models.league import League
        from src.models.match import Match
        from src.models.player import Player
        from src.models.season import Season
        from src.models.statistics import PlayerSeasonStats, PlayerStatistics
        from src.models.team import Team

        # Create all tables
        Base.metadata.create_all(bind=engine)
        logger.info("✅ Tables created successfully")
        logger.info("Created tables: seasons, leagues, teams, players, matches, player_statistics, player_season_stats")
    except Exception as e:
        logger.error(f"Failed to create tables: {e}")
        return

    logger.info("✅ Database initialization complete")


if __name__ == "__main__":
    init_database()

