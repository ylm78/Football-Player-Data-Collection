# Guide de Démarrage Rapide

## 🚀 Installation Rapide

### Prérequis
- Python 3.10 ou supérieur
- PostgreSQL 12 ou supérieur
- Git

### Étapes

1. **Cloner et naviguer dans le projet**
```bash
cd Football-Player-Data-Collection
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Configurer PostgreSQL**
```bash
# Créer la base de données
createdb football_db

# Ou utiliser Docker
docker-compose up -d postgres
```

5. **Configurer les variables d'environnement**
```bash
# Copier le fichier template
cp env.template .env

# Éditer .env avec vos configurations
# - Clés API (Football-Data.org ou API-Football)
# - Credentials PostgreSQL
```

6. **Initialiser la base de données**
```bash
python scripts/init_db.py
```

7. **Tester l'installation**
```bash
# Vérifier que tout fonctionne
python src/main.py --help
```

## 📝 Obtenir une Clé API

### Option 1 : Football-Data.org (Recommandé pour débuter)
1. Aller sur https://www.football-data.org/
2. S'inscrire gratuitement
3. Obtenir votre clé API
4. Ajouter dans `.env` : `FOOTBALL_DATA_API_KEY=votre_cle`

### Option 2 : API-Football (RapidAPI)
1. Aller sur https://rapidapi.com/api-sports/api/api-football
2. S'abonner (plan gratuit disponible)
3. Obtenir votre clé
4. Ajouter dans `.env` : `API_FOOTBALL_KEY=votre_cle`

## 🎯 Premiers Pas

### Collecte Manuelle
```bash
python src/main.py collect
```

### Démarrer le Scheduler
```bash
python src/main.py scheduler
```

### Analyser les Données
```bash
python src/main.py analyze
```

## 🐳 Utilisation avec Docker

```bash
# Démarrer tous les services
docker-compose up -d

# Voir les logs
docker-compose logs -f app

# Arrêter
docker-compose down
```

## 📊 Vérifier les Données

```bash
# Se connecter à PostgreSQL
psql -U user -d football_db

# Voir les tables
\dt

# Compter les joueurs
SELECT COUNT(*) FROM players;
```

## 🛠️ Commandes Utiles

```bash
# Avec Makefile
make setup      # Installation complète
make test       # Lancer les tests
make lint       # Vérifier le code
make format     # Formater le code
make clean      # Nettoyer les fichiers temporaires
```

## ❓ Problèmes Courants

### Erreur de connexion à la base de données
- Vérifier que PostgreSQL est démarré
- Vérifier les credentials dans `.env`
- Vérifier que la base de données existe

### Erreur API
- Vérifier que votre clé API est correcte
- Vérifier les limites de rate limiting
- Vérifier la connexion internet

### Erreur d'import
- Vérifier que l'environnement virtuel est activé
- Réinstaller les dépendances : `pip install -r requirements.txt`

## 📚 Prochaines Étapes

1. Lire la [Documentation des Sprints](./SPRINTS.md)
2. Commencer par le **Sprint 1** : Modèles de Données
3. Suivre les sprints dans l'ordre pour construire le projet progressivement

