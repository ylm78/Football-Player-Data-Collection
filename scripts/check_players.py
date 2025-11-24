"""Script pour vérifier le nombre de joueurs collectés."""
import sys
from pathlib import Path

# Add src directory to path
project_root = Path(__file__).parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from sqlalchemy import func

from database.models_loader import Player, Team
from database.session import SessionLocal
from collectors.football_data_org import FootballDataOrgCollector

db = SessionLocal()
collector = FootballDataOrgCollector()

try:
    print("=" * 60)
    print("📊 VÉRIFICATION DES JOUEURS COLLECTÉS")
    print("=" * 60)
    
    total_players = db.query(Player).count()
    total_teams = db.query(Team).count()
    
    print(f"\n✅ Total: {total_players} joueurs dans {total_teams} équipes")
    print(f"📈 Moyenne: {total_players / total_teams:.1f} joueurs par équipe\n")
    
    # Compter par équipe
    players_by_team = (
        db.query(Team.name, Team.api_team_id, func.count(Player.id).label("count"))
        .join(Player, Team.id == Player.team_id, isouter=True)
        .group_by(Team.id, Team.name, Team.api_team_id)
        .order_by(func.count(Player.id).desc())
        .all()
    )
    
    print("Détail par équipe:")
    print("-" * 60)
    
    teams_missing = []
    total_expected = 0
    total_collected = 0
    
    for team_name, api_team_id, count in players_by_team:
        count = count or 0
        total_collected += count
        
        # Vérifier ce que l'API retourne
        try:
            api_players = collector.get_players(api_team_id)
            api_count = len(api_players) if api_players else 0
            total_expected += api_count
            
            if api_count == 0:
                status = "❌"
                teams_missing.append(team_name)
            elif count < api_count:
                status = "⚠️"
                teams_missing.append(f"{team_name} ({api_count - count} manquants)")
            else:
                status = "✅"
            
            print(f"{status} {team_name:35} {count:3}/{api_count:3} joueurs")
        except Exception as e:
            print(f"❌ {team_name:35} {count:3}/?   (erreur API: {e})")
            teams_missing.append(team_name)
    
    print("-" * 60)
    print(f"\n📊 Résumé:")
    print(f"   • Joueurs collectés: {total_collected}")
    print(f"   • Joueurs disponibles via API: {total_expected}")
    print(f"   • Taux de collecte: {(total_collected/total_expected*100) if total_expected > 0 else 0:.1f}%")
    
    if teams_missing:
        print(f"\n⚠️  {len(teams_missing)} équipes avec des problèmes:")
        for team in teams_missing:
            print(f"   • {team}")
        print("\n💡 Pour collecter les joueurs manquants:")
        print("   python run.py collect")
    else:
        print("\n✅ Tous les joueurs disponibles ont été collectés !")
    
    print("\n" + "=" * 60)
    print("ℹ️  Note: L'API Football-Data.org retourne uniquement")
    print("   les joueurs dans le 'squad' (effectif principal) de chaque équipe.")
    print("   Une équipe de Premier League a généralement 25-40 joueurs.")
    print("=" * 60)

finally:
    db.close()

