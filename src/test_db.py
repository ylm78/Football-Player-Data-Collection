"""Test database connection."""
import sys
from pathlib import Path

# Setup path
project_root = Path(__file__).parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from sqlalchemy import text

from config.settings import settings
from database.session import SessionLocal


def test_connection():
    """Test database connection."""
    print("🔗 DATABASE_URL utilisé par l'app :", settings.database_url)
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        print("✅ Connexion à la base OK !")
        db.close()
    except Exception as e:
        print(f"❌ Erreur de connexion : {e}")
        print("\n💡 Vérifiez que :")
        print("   1. PostgreSQL est démarré")
        print("   2. Le fichier .env existe et contient les bonnes credentials")
        print("   3. La base de données existe")


if __name__ == "__main__":
    test_connection()
