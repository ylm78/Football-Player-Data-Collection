"""Football-Data.org API collector."""
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional

import requests
from loguru import logger

# Setup path
project_root = Path(__file__).parent.parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from config.settings import settings


class FootballDataOrgCollector:
    """Collector for Football-Data.org API."""

    def __init__(self):
        """Initialize collector."""
        self.api_key = settings.football_data_api_key
        self.base_url = settings.football_data_base_url
        self.headers = {
            "X-Auth-Token": self.api_key,
            "Content-Type": "application/json",
        } if self.api_key else {}
        self.request_delay = 1.0  # Delay between requests to avoid rate limiting

    def _make_request(self, endpoint: str, retries: int = 3) -> Optional[Dict]:
        """Make API request with retry logic."""
        url = f"{self.base_url}/{endpoint}"
        
        for attempt in range(retries):
            try:
                # Add delay to avoid rate limiting
                if attempt > 0:
                    wait_time = 2 ** attempt  # Exponential backoff
                    logger.info(f"Waiting {wait_time}s before retry {attempt + 1}/{retries}")
                    time.sleep(wait_time)
                else:
                    time.sleep(self.request_delay)  # Small delay between requests
                
                response = requests.get(url, headers=self.headers, timeout=10)
                
                # Handle rate limiting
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
                    logger.error(f"Rate limit exceeded for {endpoint} after {retries} attempts")
                    return None
                logger.error(f"HTTP error for {endpoint}: {e}")
                return None
            except requests.exceptions.RequestException as e:
                if attempt < retries - 1:
                    continue
                logger.error(f"API request failed for {endpoint}: {e}")
                return None
        
        return None

    def get_leagues(self) -> List[Dict]:
        """Get available leagues."""
        data = self._make_request("competitions")
        if data and "competitions" in data:
            return data["competitions"]
        return []

    def get_teams(self, league_code: str = "PL") -> List[Dict]:
        """Get teams for a league."""
        data = self._make_request(f"competitions/{league_code}/teams")
        if data and "teams" in data:
            return data["teams"]
        return []

    def get_players(self, team_id: int) -> List[Dict]:
        """Get players for a team."""
        data = self._make_request(f"teams/{team_id}")
        if data and "squad" in data:
            return data["squad"]
        return []

    def get_matches(self, league_code: str = "PL", limit: int = 10) -> List[Dict]:
        """Get recent matches for a league."""
        data = self._make_request(f"competitions/{league_code}/matches?limit={limit}")
        if data and "matches" in data:
            return data["matches"]
        return []

