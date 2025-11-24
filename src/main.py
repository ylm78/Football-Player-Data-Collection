"""Main entry point for the Football Data Collection application."""

import sys
from pathlib import Path

# Setup path
project_root = Path(__file__).parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

import click
from loguru import logger

from config.settings import settings


@click.group()
def cli():
    """Football Player Data Collection CLI."""
    logger.info("Starting Football Data Collection application")
    logger.info(f"Environment: {settings.environment}")


@cli.command()
def collect():
    """Collect data from APIs and store in database."""
    logger.info("Starting data collection...")
    
    if not settings.football_data_api_key:
        logger.error("❌ FOOTBALL_DATA_API_KEY not set in .env file!")
        logger.info("Please add your API key to the .env file")
        click.echo("❌ API key missing. Please configure FOOTBALL_DATA_API_KEY in .env")
        return
    
    try:
        # Import models first to register them
        from src.models import Player, Team  # noqa: F401
        
        from src.collectors.football_data_org import FootballDataOrgCollector
        from src.database.session import SessionLocal
        from src.database.manager import DatabaseManager
        
        collector = FootballDataOrgCollector()
        db = SessionLocal()
        manager = DatabaseManager(db)
        
        try:
            # Get Premier League teams
            logger.info("Fetching Premier League teams...")
            teams_data = collector.get_teams("PL")
            
            if not teams_data:
                logger.warning("No teams found. Check your API key and network connection.")
                click.echo("⚠️  No teams found. Check your API key.")
                return
            
            logger.info(f"Found {len(teams_data)} teams")
            
            # Create/update teams and collect players
            players_count = 0
            teams_with_errors = []
            
            for idx, team_data in enumerate(teams_data, 1):
                team_name = team_data.get("name", "Unknown")
                team_id = team_data.get("id")
                
                logger.info(f"[{idx}/{len(teams_data)}] Processing {team_name}...")
                
                # Create or get team
                team = db.query(Team).filter(Team.api_team_id == team_id).first()
                if not team:
                    team = Team(
                        name=team_name,
                        short_name=team_data.get("shortName", ""),
                        api_team_id=team_id,
                        tla=team_data.get("tla", ""),
                    )
                    db.add(team)
                    db.commit()
                    db.refresh(team)
                    logger.info(f"Created team: {team.name}")
                
                # Check if team already has players
                # Only skip if team has a reasonable number of players (at least 15)
                existing_players_count = db.query(Player).filter(Player.team_id == team.id).count()
                if existing_players_count >= 15:
                    logger.info(f"Team {team_name} already has {existing_players_count} players, skipping...")
                    continue
                elif existing_players_count > 0:
                    logger.info(f"Team {team_name} has only {existing_players_count} players, will try to collect more...")
                
                # Get players for this team
                players_data = collector.get_players(team_id)
                
                if not players_data:
                    logger.warning(f"⚠️  No players data for {team_name} (team_id: {team_id})")
                    teams_with_errors.append(team_name)
                    continue
                
                if len(players_data) == 0:
                    logger.warning(f"⚠️  Empty players list for {team_name}")
                    teams_with_errors.append(team_name)
                    continue
                
                # Add players
                new_players = 0
                for player_data in players_data:
                    # Check if player exists
                    existing = db.query(Player).filter(
                        Player.api_player_id == player_data.get("id")
                    ).first()
                    
                    if not existing:
                        player = Player(
                            name=player_data.get("name", ""),
                            position=player_data.get("position", ""),
                            team_id=team.id,
                            api_player_id=player_data.get("id"),
                            nationality=player_data.get("nationality", ""),
                            date_of_birth=player_data.get("dateOfBirth"),
                            shirt_number=player_data.get("shirtNumber"),
                        )
                        db.add(player)
                        new_players += 1
                        players_count += 1
                
                db.commit()
                logger.info(f"✅ {team_name}: Added {new_players} new players (total in squad: {len(players_data)})")
            
            if teams_with_errors:
                logger.warning(f"⚠️  {len(teams_with_errors)} teams had errors: {', '.join(teams_with_errors)}")
                logger.info("💡 You can run the collect command again to retry these teams")
            
            logger.info(f"✅ Collection complete! Added {players_count} new players")
            click.echo(f"✅ Successfully collected {players_count} players from {len(teams_data)} teams")
            
        finally:
            db.close()
            
    except Exception as e:
        logger.error(f"Collection failed: {e}")
        click.echo(f"❌ Error during collection: {e}")


@cli.command()
def scheduler():
    """Start the scheduler for automatic data collection."""
    logger.info("Starting scheduler...")
    # TODO: Implement scheduler
    click.echo("Scheduler not yet implemented")


@cli.command()
def collect_market_values():
    """Collect and update market values for all players."""
    logger.info("Starting market values collection...")
    
    try:
        from src.models import Player  # noqa: F401
        from src.collectors.api_football import MarketValueCollector
        from src.database.session import SessionLocal
        from datetime import datetime
        
        collector = MarketValueCollector()
        db = SessionLocal()
        
        try:
            # Get all players without market value
            players = db.query(Player).filter(
                (Player.market_value.is_(None)) | (Player.market_value == 0)
            ).all()
            
            if not players:
                logger.info("All players already have market values")
                click.echo("✅ All players already have market values")
                return
            
            logger.info(f"Found {len(players)} players without market value")
            click.echo(f"📊 Updating market values for {len(players)} players...")
            
            updated = 0
            for idx, player in enumerate(players, 1):
                try:
                    player_data = {
                        "name": player.name,
                        "position": player.position,
                        "date_of_birth": player.date_of_birth.isoformat() if player.date_of_birth else None,
                        "api_player_id": player.api_player_id,
                    }
                    
                    market_value = collector.get_market_value(player_data)
                    
                    if market_value:
                        player.market_value = market_value
                        updated += 1
                        
                        if idx % 10 == 0:
                            db.commit()
                            logger.info(f"Updated {idx}/{len(players)} players...")
                    
                except Exception as e:
                    logger.warning(f"Error updating market value for {player.name}: {e}")
                    continue
            
            db.commit()
            logger.info(f"✅ Market values collection complete! Updated {updated} players")
            click.echo(f"✅ Successfully updated market values for {updated} players")
            
        finally:
            db.close()
            
    except Exception as e:
        logger.error(f"Market values collection failed: {e}")
        click.echo(f"❌ Error during market values collection: {e}")


@cli.command()
def analyze():
    """Analyze collected data and show top players."""
    logger.info("Starting analysis...")
    # TODO: Implement analysis
    click.echo("Analysis not yet implemented")


if __name__ == "__main__":
    cli()
