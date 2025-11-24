"""API collectors for market values."""
import sys
import time
import re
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


class TransfermarktAPICollector:
    """Collector for Transfermarkt data via RapidAPI."""

    def __init__(self):
        """Initialize collector."""
        self.api_key = getattr(settings, 'api_football_key', None)
        self.base_url = "https://transfermarkt-api.p.rapidapi.com"
        self.headers = {
            "X-RapidAPI-Key": self.api_key,
            "X-RapidAPI-Host": "transfermarkt-api.p.rapidapi.com",
        } if self.api_key else {}
        self.request_delay = 1.0

    def _make_request(self, endpoint: str, params: Optional[Dict] = None, retries: int = 3) -> Optional[Dict]:
        """Make API request with retry logic."""
        url = f"{self.base_url}/{endpoint}"
        params = params or {}
        
        for attempt in range(retries):
            try:
                if attempt > 0:
                    wait_time = 2 ** attempt
                    logger.info(f"Waiting {wait_time}s before retry {attempt + 1}/{retries}")
                    time.sleep(wait_time)
                else:
                    time.sleep(self.request_delay)
                
                response = requests.get(url, headers=self.headers, params=params, timeout=10)
                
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

    def search_player(self, player_name: str) -> Optional[Dict]:
        """Search for a player by name."""
        if not self.api_key:
            return None
        
        data = self._make_request("search", params={"query": player_name})
        if data and "results" in data and len(data["results"]) > 0:
            return data["results"][0]
        return None

    def get_player_market_value(self, player_name: str, team_name: Optional[str] = None) -> Optional[float]:
        """Get market value for a player by name."""
        if not self.api_key:
            return None
        
        # Search for player
        player_data = self.search_player(player_name)
        if not player_data:
            return None
        
        # Get player details
        player_id = player_data.get("id")
        if not player_id:
            return None
        
        # Get player profile with market value
        profile_data = self._make_request(f"players/{player_id}")
        if profile_data:
            # Market value is usually in the profile
            market_value_str = profile_data.get("marketValue") or profile_data.get("market_value")
            if market_value_str:
                return self._parse_market_value(market_value_str)
        
        return None

    def _parse_market_value(self, value_str: str) -> Optional[float]:
        """Parse market value string (e.g., '€50.00m', '€1.5m') to float."""
        if not value_str:
            return None
        
        # Remove currency symbols and spaces
        value_str = value_str.replace("€", "").replace("$", "").strip()
        
        # Extract number and multiplier
        match = re.search(r"([\d.]+)\s*([kmKM])?", value_str)
        if not match:
            return None
        
        number = float(match.group(1))
        multiplier = match.group(2) or ""
        
        # Convert to euros
        if multiplier.lower() == "k":
            return number * 1000
        elif multiplier.lower() == "m":
            return number * 1000000
        else:
            return number


class APIFootballCollector:
    """Collector for API-Football (RapidAPI) to get player data."""

    def __init__(self):
        """Initialize collector."""
        self.api_key = getattr(settings, 'api_football_key', None)
        self.base_url = "https://api-football-v1.p.rapidapi.com/v3"
        self.headers = {
            "X-RapidAPI-Key": self.api_key,
            "X-RapidAPI-Host": "api-football-v1.p.rapidapi.com",
        } if self.api_key else {}
        self.request_delay = 1.0

    def _make_request(self, endpoint: str, params: Optional[Dict] = None, retries: int = 3) -> Optional[Dict]:
        """Make API request with retry logic."""
        url = f"{self.base_url}/{endpoint}"
        params = params or {}
        
        for attempt in range(retries):
            try:
                if attempt > 0:
                    wait_time = 2 ** attempt
                    logger.info(f"Waiting {wait_time}s before retry {attempt + 1}/{retries}")
                    time.sleep(wait_time)
                else:
                    time.sleep(self.request_delay)
                
                response = requests.get(url, headers=self.headers, params=params, timeout=10)
                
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

    def get_player_market_value(self, player_id: int, player_name: str) -> Optional[float]:
        """Get market value for a player by ID (API-Football doesn't always have market values)."""
        # API-Football v3 might have market values in player details
        data = self._make_request("players", params={"id": player_id})
        if data and "response" in data and len(data["response"]) > 0:
            player = data["response"][0]
            # Check various possible fields
            value = player.get("player", {}).get("marketValue") or \
                   player.get("player", {}).get("value") or \
                   player.get("marketValue") or \
                   player.get("value")
            if value:
                return float(value)
        return None


class TransfermarktCollector:
    """Collector for Transfermarkt data (via web scraping or alternative API)."""
    
    def __init__(self):
        """Initialize collector."""
        # Using a free alternative: Football-Transfers API or similar
        # For now, we'll use estimated values based on position and age
        pass
    
    def estimate_market_value(self, position: str, age: Optional[int] = None) -> float:
        """Estimate market value based on position and age."""
        # Base values by position (in euros)
        base_values = {
            "Goalkeeper": 5000000,
            "Defence": 8000000,
            "Defender": 8000000,
            "Midfield": 10000000,
            "Midfielder": 10000000,
            "Offence": 15000000,
            "Forward": 15000000,
            "Attacker": 15000000,
        }
        
        base = base_values.get(position, 5000000)
        
        # Age multiplier (peak around 25-28)
        if age:
            if 22 <= age <= 28:
                multiplier = 1.5
            elif 18 <= age <= 21:
                multiplier = 1.2
            elif 29 <= age <= 32:
                multiplier = 1.0
            else:
                multiplier = 0.7
        else:
            multiplier = 1.0
        
        return base * multiplier


class MarketValueCollector:
    """Main collector that tries multiple sources for market values."""
    
    def __init__(self):
        """Initialize collector."""
        self.transfermarkt = TransfermarktAPICollector()
        self.api_football = APIFootballCollector()
        self.estimation = TransfermarktCollector()
    
    def get_market_value(self, player_data: Dict) -> Optional[float]:
        """Get market value from available sources."""
        player_name = player_data.get("name")
        team_name = player_data.get("team_name")
        
        if not player_name:
            logger.warning("No player name provided for market value lookup")
            return None
        
        # Try Transfermarkt API first (best source for market values)
        if self.transfermarkt.api_key:
            try:
                value = self.transfermarkt.get_player_market_value(player_name, team_name)
                if value:
                    logger.info(f"✅ Got market value from Transfermarkt API: {value:,.0f}€ for {player_name}")
                    return float(value)
            except Exception as e:
                logger.warning(f"Transfermarkt API error for {player_name}: {e}")
        
        # Try API-Football as fallback
        if self.api_football.api_key:
            player_id = player_data.get("api_player_id")
            if player_id:
                try:
                    value = self.api_football.get_player_market_value(player_id, player_name)
                    if value:
                        logger.info(f"✅ Got market value from API-Football: {value:,.0f}€ for {player_name}")
                        return float(value)
                except Exception as e:
                    logger.warning(f"API-Football error for {player_name}: {e}")
        
        # Fallback to estimation if no API available
        position = player_data.get("position")
        date_of_birth = player_data.get("date_of_birth")
        age = None
        if date_of_birth:
            from datetime import datetime
            try:
                if isinstance(date_of_birth, str):
                    birth_date = datetime.strptime(date_of_birth, "%Y-%m-%d")
                else:
                    birth_date = date_of_birth
                age = (datetime.now() - birth_date).days // 365
            except:
                pass
        
        estimated = self.estimation.estimate_market_value(position, age)
        logger.info(f"⚠️  Using estimated value {estimated:,.0f}€ for {player_name} (no API data available)")
        return estimated

