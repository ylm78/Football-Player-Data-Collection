# Football Player Data Collection - Projet d'Analyse Footballistique

## 📋 Description du Projet

Ce projet vise à collecter, stocker et analyser les données des joueurs de football les plus performants depuis le début de la saison 2025/2026. Le système collecte automatiquement des données sur les joueurs et les met à jour périodiquement pour maintenir une base de données à jour.

## 🎯 Objectifs

- **Collecte Automatisée** : Récupérer les données des joueurs depuis des sources fiables (APIs football)
- **Stockage Structuré** : Maintenir une base de données relationnelle avec les métriques clés
- **Mise à Jour Périodique** : Automatiser la collecte de données à intervalles réguliers
- **Interface Web** : Consulter et visualiser les données via une interface web moderne
- **API REST** : Accéder aux données via une API REST documentée
- **Analyse et Visualisation** : Fournir des outils pour analyser les performances des joueurs

## 🏗️ Architecture

```
football-data-collection/
├── src/
│   ├── collectors/          # Modules de collecte de données
│   ├── database/            # Gestion de la base de données
│   ├── models/              # Modèles de données
│   ├── processors/          # Traitement et transformation des données
│   ├── schedulers/          # Planification des tâches
│   ├── web/                 # Interface web et API REST
│   └── utils/               # Utilitaires
├── data/                    # Données brutes et exportées
├── tests/                   # Tests unitaires et d'intégration
├── docs/                    # Documentation technique
├── config/                  # Fichiers de configuration
└── scripts/                 # Scripts utilitaires
```

## 🚀 Technologies

- **Python 3.10+** : Langage principal
- **FastAPI** : Framework web moderne et performant
- **SQLAlchemy** : ORM pour la base de données
- **PostgreSQL** : Base de données relationnelle
- **APScheduler** : Planification des tâches
- **Requests** : Requêtes HTTP pour les APIs
- **Pandas** : Manipulation de données
- **Pydantic** : Validation des données
- **Jinja2** : Templates pour l'interface web
- **Uvicorn** : Serveur ASGI pour FastAPI

## 📦 Installation Rapide

**👉 Commencez par lire [START_HERE.md](START_HERE.md) pour un guide pas à pas !**

```bash
# 1. Installer les dépendances
pip install -r requirements.txt

# 2. Configurer PostgreSQL (avec Docker)
docker-compose up -d postgres

# 3. Créer le fichier .env
cp env.template .env
# Éditer .env et ajouter VOS CLÉS API

# 4. Tester la connexion
make test-db

# 5. Démarrer l'interface web
make web
```

## 🔧 Configuration

1. Créer un fichier `.env` à partir de `env.template`
2. Configurer vos clés API (Football-Data.org, API-Football, etc.)
3. Configurer la connexion à la base de données PostgreSQL
4. Lancer la migration de la base de données : `python scripts/init_db.py`

## 📊 Utilisation

### Collecte de Données

```bash
# Lancer la collecte manuelle
python src/main.py collect

# Lancer le scheduler (collecte automatique)
python src/main.py scheduler

# Exporter les données
python scripts/export_data.py
```

### Interface Web

```bash
# Démarrer le serveur web
python src/web/app.py
# Ou avec uvicorn directement
uvicorn src.web.app:app --reload

# Accéder à l'interface web
# http://localhost:8078

# Accéder à la documentation API
# http://localhost:8078/docs
```

### Avec Docker

```bash
# Démarrer tous les services (DB + Web)
docker-compose up -d

# Accéder à l'interface web
# http://localhost:8078
```

## 📈 Roadmap

Voir [SPRINTS.md](./docs/SPRINTS.md) pour le détail des sprints et la roadmap complète.

## 📝 Documentation

- [Vision du Projet](./docs/VISION.md)
- [Sprints et Roadmap](./docs/SPRINTS.md)
- [Architecture Technique](./docs/ARCHITECTURE.md)
- [Interface Web](./docs/WEB_INTERFACE.md)
- [Guide de Démarrage Rapide](./docs/QUICKSTART.md)

## 🤝 Contribution

Ce projet est actuellement en développement solo, mais la structure est conçue pour être extensible et professionnelle.

## 📄 Licence

MIT License

