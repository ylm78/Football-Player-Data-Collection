"""Script de migration pour transformer le schéma Player."""
import sys
from pathlib import Path

# Setup path
project_root = Path(__file__).parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from sqlalchemy import text
from src.database.session import SessionLocal, engine
from loguru import logger


def migrate_player_schema():
    """Migrer le schéma de la table players."""
    db = SessionLocal()
    
    try:
        logger.info("Début de la migration du schéma Player...")
        
        # Vérifier si les nouvelles colonnes existent déjà
        with engine.connect() as conn:
            result = conn.execute(text("""
                SELECT column_name 
                FROM information_schema.columns 
                WHERE table_name = 'players' AND column_name = 'nom'
            """))
            has_new_schema = result.fetchone() is not None
        
        if has_new_schema:
            logger.info("Le nouveau schéma existe déjà. Migration non nécessaire.")
            return
        
        logger.info("Ajout des nouvelles colonnes...")
        
        # Ajouter les nouvelles colonnes
        with engine.connect() as conn:
            # Ajouter les colonnes une par une
            conn.execute(text("""
                ALTER TABLE players 
                ADD COLUMN IF NOT EXISTS nom VARCHAR(100),
                ADD COLUMN IF NOT EXISTS prenom VARCHAR(100),
                ADD COLUMN IF NOT EXISTS poste VARCHAR(50),
                ADD COLUMN IF NOT EXISTS nationalite VARCHAR(100),
                ADD COLUMN IF NOT EXISTS age INTEGER,
                ADD COLUMN IF NOT EXISTS club VARCHAR(150),
                ADD COLUMN IF NOT EXISTS nb_matchs INTEGER DEFAULT 0,
                ADD COLUMN IF NOT EXISTS minutes_jouees FLOAT DEFAULT 0,
                ADD COLUMN IF NOT EXISTS buts INTEGER DEFAULT 0,
                ADD COLUMN IF NOT EXISTS passes_decisives INTEGER DEFAULT 0,
                ADD COLUMN IF NOT EXISTS moyenne_notes FLOAT,
                ADD COLUMN IF NOT EXISTS xG FLOAT,
                ADD COLUMN IF NOT EXISTS npxG FLOAT,
                ADD COLUMN IF NOT EXISTS xA FLOAT,
                ADD COLUMN IF NOT EXISTS xT FLOAT
            """))
            conn.commit()
        
        logger.info("Migration des données existantes...")
        
        # Migrer les données existantes
        with engine.connect() as conn:
            # Si 'name' existe, le diviser en nom et prenom
            result = conn.execute(text("""
                SELECT column_name 
                FROM information_schema.columns 
                WHERE table_name = 'players' AND column_name = 'name'
            """))
            has_name_column = result.fetchone() is not None
            
            if has_name_column:
                # Diviser 'name' en prenom et nom (approximation)
                conn.execute(text("""
                    UPDATE players 
                    SET 
                        prenom = SPLIT_PART(name, ' ', 1),
                        nom = CASE 
                            WHEN POSITION(' ' IN name) > 0 
                            THEN SUBSTRING(name FROM POSITION(' ' IN name) + 1)
                            ELSE ''
                        END
                    WHERE nom IS NULL OR prenom IS NULL
                """))
                
                # Migrer position -> poste
                conn.execute(text("""
                    UPDATE players 
                    SET poste = position 
                    WHERE poste IS NULL AND position IS NOT NULL
                """))
                
                # Migrer nationality -> nationalite
                conn.execute(text("""
                    UPDATE players 
                    SET nationalite = nationality 
                    WHERE nationalite IS NULL AND nationality IS NOT NULL
                """))
                
                # Migrer team -> club (via relation)
                conn.execute(text("""
                    UPDATE players p
                    SET club = t.name
                    FROM teams t
                    WHERE p.team_id = t.id 
                    AND p.club IS NULL
                """))
                
                # Calculer l'âge si date_of_birth existe
                conn.execute(text("""
                    UPDATE players 
                    SET age = EXTRACT(YEAR FROM AGE(date_of_birth))
                    WHERE age IS NULL AND date_of_birth IS NOT NULL
                """))
                
                conn.commit()
        
        logger.info("✅ Migration terminée avec succès!")
        
        # Afficher un résumé
        with engine.connect() as conn:
            result = conn.execute(text("SELECT COUNT(*) FROM players"))
            total = result.scalar()
            result = conn.execute(text("SELECT COUNT(*) FROM players WHERE nom IS NOT NULL AND prenom IS NOT NULL"))
            migrated = result.scalar()
            logger.info(f"Total joueurs: {total}, Migrés: {migrated}")
        
    except Exception as e:
        logger.error(f"Erreur lors de la migration: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    migrate_player_schema()

