"""Collector for match statistics from APIs."""
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime

import requests
from loguru import logger

# Setup path
project_root = Path(__file__).parent.parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from config.settings import settings


class MatchStatisticsCollector:
    """Collector for match statistics from Football-Data.org and API-Football."""

    def __init__(self):
        """Initialize collector."""
        self.football_data_api_key = settings.football_data_api_key
        self.api_football_key = getattr(settings, 'api_football_key', None)
        
        # Football-Data.org
        self.football_data_base_url = settings.football_data_base_url
        self.football_data_headers = {
            "X-Auth-Token": self.football_data_api_key,
            "Content-Type": "application/json",
        } if self.football_data_api_key else {}
        
        # API-Football (RapidAPI)
        self.api_football_base_url = "https://api-football-v1.p.rapidapi.com/v3"
        self.api_football_headers = {
            "X-RapidAPI-Key": self.api_football_key,
            "X-RapidAPI-Host": "api-football-v1.p.rapidapi.com",
        } if self.api_football_key else {}
        
        self.request_delay = 1.0

    def _make_request(self, url: str, headers: Dict, params: Optional[Dict] = None, retries: int = 3) -> Optional[Dict]:
        """Make API request with retry logic."""
        params = params or {}
        
        for attempt in range(retries):
            try:
                if attempt > 0:
                    wait_time = 2 ** attempt
                    logger.info(f"Waiting {wait_time}s before retry {attempt + 1}/{retries}")
                    time.sleep(wait_time)
                else:
                    time.sleep(self.request_delay)
                
                response = requests.get(url, headers=headers, params=params, timeout=10)
                
                if response.status_code == 429:
                    retry_after = int(response.headers.get("Retry-After", 60))
                    logger.warning(f"Rate limit hit. Waiting {retry_after} seconds...")
                    time.sleep(retry_after)
                    continue
                
                response.raise_for_status()
                return response.json()
                
            except requests.exceptions.HTTPError as e:
                if e.response.status_code == 429:
                    if attempt < retries - 1:
                        continue
                    logger.error(f"Rate limit exceeded after {retries} attempts")
                    return None
                logger.error(f"HTTP error: {e}")
                return None
            except requests.exceptions.RequestException as e:
                if attempt < retries - 1:
                    continue
                logger.error(f"API request failed: {e}")
                return None
        
        return None

    def get_matches_from_football_data(self, league_code: str = "PL", season: int = 2025) -> List[Dict]:
        """Get matches from Football-Data.org."""
        if not self.football_data_api_key:
            logger.warning("Football-Data.org API key not set")
            return []
        
        endpoint = f"competitions/{league_code}/matches?season={season}"
        url = f"{self.football_data_base_url}/{endpoint}"
        
        data = self._make_request(url, self.football_data_headers)
        if data and "matches" in data:
            return data["matches"]
        return []

    def get_match_statistics_from_api_football(self, fixture_id: int) -> Optional[Dict]:
        """Get detailed match statistics from API-Football."""
        if not self.api_football_key:
            logger.warning("API-Football key not set")
            return None
        
        url = f"{self.api_football_base_url}/fixtures/players"
        params = {"fixture": fixture_id}
        
        data = self._make_request(url, self.api_football_headers, params)
        if data and "response" in data:
            return data["response"]
        return None

    def extract_player_statistics_from_match(self, match_data: Dict) -> List[Dict]:
        """Extract player statistics from a match."""
        player_stats = []
        
        # Football-Data.org format
        if "score" in match_data and "fullTime" in match_data["score"]:
            # Note: Football-Data.org ne fournit pas de stats détaillées par joueur
            # Il faut utiliser API-Football pour cela
            pass
        
        # API-Football format
        if isinstance(match_data, list):
            for team_data in match_data:
                if "players" in team_data:
                    for player_data in team_data["players"]:
                        stats = {
                            "player_id": player_data.get("id"),
                            "player_name": player_data.get("name"),
                            "minutes_played": player_data.get("statistics", [{}])[0].get("games", {}).get("minutes", 0),
                            "goals": player_data.get("statistics", [{}])[0].get("goals", {}).get("total", 0),
                            "assists": player_data.get("statistics", [{}])[0].get("goals", {}).get("assists", 0),
                        }
                        player_stats.append(stats)
        
        return player_stats

    def collect_season_statistics(self, league_code: str = "PL", season: int = 2025) -> Dict[str, Dict]:
        """Collect all player statistics for a season."""
        logger.info(f"Collecting statistics for {league_code} season {season}...")
        
        # Get matches
        matches = self.get_matches_from_football_data(league_code, season)
        logger.info(f"Found {len(matches)} matches")
        
        # Aggregate statistics by player
        player_stats_aggregated = {}
        
        for match in matches:
            match_id = match.get("id")
            if not match_id:
                continue
            
            # Try to get detailed stats from API-Football
            if self.api_football_key:
                # Note: Need to map Football-Data.org match ID to API-Football fixture ID
                # This requires additional mapping logic
                pass
            
            # For now, we can extract basic info from Football-Data.org
            # But detailed stats require API-Football
            
        return player_stats_aggregated

