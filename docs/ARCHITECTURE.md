# Architecture Technique - Football Player Data Collection

## 🏗️ Vue d'Ensemble

Architecture modulaire et scalable conçue pour la collecte, le stockage et l'analyse de données footballistiques.

## 📐 Architecture Générale

```
┌─────────────────────────────────────────────────────────┐
│                    External APIs                        │
│         (Football-Data.org, API-Football, etc.)         │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                  Data Collectors                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ API Collector│  │ File Parser  │  │ Web Scraper │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                 Data Processors                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ Transformer  │  │ Validator    │  │ Aggregator  │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Database Manager (ORM)                     │
│                    SQLAlchemy                           │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                  PostgreSQL Database                    │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐│
│  │ Players  │  │ Teams    │  │ Matches  │  │ Stats    ││
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘│
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                  Analytics Layer                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ Queries      │  │ Aggregations │  │ Exports      │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
         ┌───────────┴───────────┐
         │                       │
         ▼                       ▼
┌──────────────────┐   ┌─────────────────────────────────┐
│  Web Interface   │   │  Scheduler (APScheduler)       │
│  (FastAPI)       │   │  Automated Data Collection    │
│                  │   └─────────────────────────────────┘
│  ┌────────────┐  │
│  │ API REST   │  │
│  │ Endpoints  │  │
│  └────────────┘  │
│  ┌────────────┐  │
│  │ Templates  │  │
│  │ (Jinja2)   │  │
│  └────────────┘  │
│  ┌────────────┐  │
│  │ Frontend   │  │
│  │ (HTML/CSS) │  │
│  └────────────┘  │
└──────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────┐
│                    Web Browser                          │
│              User Interface & Dashboard                  │
└─────────────────────────────────────────────────────────┘
```

## 📁 Structure des Modules

### `src/collectors/`
Modules responsables de la collecte de données depuis différentes sources.

```
collectors/
├── __init__.py
├── base_collector.py      # Classe abstraite pour les collectors
├── api_collector.py       # Collecte depuis APIs REST
├── football_data_org.py   # Implémentation spécifique Football-Data.org
└── api_football.py        # Implémentation API-Football (RapidAPI)
```

**Responsabilités** :
- Faire des requêtes HTTP aux APIs
- Gérer l'authentification et les clés API
- Gérer le rate limiting
- Parser les réponses JSON

### `src/database/`
Gestion de la base de données et opérations CRUD.

```
database/
├── __init__.py
├── connection.py          # Configuration de connexion DB
├── manager.py             # Gestionnaire principal DB
├── migrations/            # Scripts de migration
│   └── init_schema.py
└── queries.py             # Requêtes SQL complexes
```

**Responsabilités** :
- Gérer les connexions à PostgreSQL
- Exécuter les migrations
- Fournir des méthodes CRUD
- Gérer les transactions

### `src/models/`
Modèles SQLAlchemy représentant les entités de la base de données.

```
models/
├── __init__.py
├── base.py                # Classe de base avec méthodes communes
├── player.py              # Modèle Player
├── team.py                # Modèle Team
├── match.py               # Modèle Match
├── statistics.py          # Modèle PlayerStatistics
└── season.py              # Modèle Season
```

**Responsabilités** :
- Définir le schéma de la base de données
- Gérer les relations entre tables
- Validation des données

### `src/processors/`
Transformation et traitement des données brutes.

```
processors/
├── __init__.py
├── transformer.py         # Transformation API → Modèles
├── validator.py           # Validation des données
├── aggregator.py          # Agrégation de statistiques
└── calculator.py          # Calcul de métriques (danger score)
```

**Responsabilités** :
- Transformer les données API en objets Python
- Valider la cohérence des données
- Calculer les métriques agrégées
- Détecter les doublons

### `src/schedulers/`
Planification et automatisation des tâches.

```
schedulers/
├── __init__.py
├── scheduler.py           # Configuration APScheduler
└── jobs.py                # Définition des jobs
```

**Responsabilités** :
- Planifier les collectes automatiques
- Gérer l'exécution des jobs
- Logger les exécutions
- Gérer les erreurs et retries

### `src/web/`
Interface web et API REST.

```
web/
├── __init__.py
├── app.py                 # Application FastAPI principale
├── api/
│   ├── __init__.py
│   ├── routes/
│   │   ├── players.py     # Routes pour les joueurs
│   │   ├── teams.py       # Routes pour les équipes
│   │   ├── analytics.py   # Routes pour les analyses
│   │   └── statistics.py # Routes pour les statistiques
│   └── schemas.py         # Modèles Pydantic pour les réponses API
├── templates/             # Templates Jinja2
│   ├── base.html
│   ├── index.html
│   ├── players.html
│   ├── player_detail.html
│   └── analytics.html
├── static/                # Fichiers statiques
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── images/
└── dependencies.py        # Dépendances FastAPI (DB session, etc.)
```

**Responsabilités** :
- Exposer une API REST pour accéder aux données
- Servir l'interface web avec templates
- Gérer l'authentification (si nécessaire)
- Fournir la documentation API automatique (Swagger)

### `src/utils/`
Utilitaires et helpers.

```
utils/
├── __init__.py
├── logger.py              # Configuration du logging
├── config.py              # Gestion de la configuration
└── helpers.py             # Fonctions utilitaires
```

## 🗄️ Schéma de Base de Données

### Tables Principales

#### `seasons`
```sql
- id (PK, SERIAL)
- name (VARCHAR) -- "2025/2026"
- start_date (DATE)
- end_date (DATE)
- is_active (BOOLEAN)
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)
```

#### `leagues`
```sql
- id (PK, SERIAL)
- name (VARCHAR) -- "Premier League"
- country (VARCHAR)
- api_league_id (INTEGER) -- ID depuis l'API externe
- created_at (TIMESTAMP)
```

#### `teams`
```sql
- id (PK, SERIAL)
- name (VARCHAR)
- short_name (VARCHAR)
- league_id (FK -> leagues.id)
- api_team_id (INTEGER)
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)
```

#### `players`
```sql
- id (PK, SERIAL)
- name (VARCHAR)
- position (VARCHAR) -- "Forward", "Midfielder", "Defender", "Goalkeeper"
- team_id (FK -> teams.id)
- api_player_id (INTEGER)
- nationality (VARCHAR)
- date_of_birth (DATE)
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)
```

#### `matches`
```sql
- id (PK, SERIAL)
- season_id (FK -> seasons.id)
- league_id (FK -> leagues.id)
- home_team_id (FK -> teams.id)
- away_team_id (FK -> teams.id)
- match_date (DATE)
- home_score (INTEGER)
- away_score (INTEGER)
- api_match_id (INTEGER)
- created_at (TIMESTAMP)
```

#### `player_statistics`
```sql
- id (PK, SERIAL)
- player_id (FK -> players.id)
- match_id (FK -> matches.id)
- goals (INTEGER, DEFAULT 0)
- assists (INTEGER, DEFAULT 0)
- yellow_cards (INTEGER, DEFAULT 0)
- red_cards (INTEGER, DEFAULT 0)
- shots_on_target (INTEGER, DEFAULT 0)
- minutes_played (INTEGER, DEFAULT 0)
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)
```

#### `player_season_stats` (Vue matérialisée)
```sql
-- Agrégation des statistiques par joueur et saison
- player_id (FK -> players.id)
- season_id (FK -> seasons.id)
- total_goals (INTEGER)
- total_assists (INTEGER)
- total_yellow_cards (INTEGER)
- total_red_cards (INTEGER)
- total_shots_on_target (INTEGER)
- total_minutes_played (INTEGER)
- matches_played (INTEGER)
- danger_score (DECIMAL) -- Score calculé
- updated_at (TIMESTAMP)
```

### Index

```sql
-- Performance optimizations
CREATE INDEX idx_player_team ON players(team_id);
CREATE INDEX idx_match_season ON matches(season_id);
CREATE INDEX idx_stats_player_match ON player_statistics(player_id, match_id);
CREATE INDEX idx_stats_player_season ON player_season_stats(player_id, season_id);
```

## 🔄 Flux de Données

### 1. Collecte Initiale
```
API → Collector → Processor → Validator → Database
```

### 2. Mise à Jour Quotidienne
```
Scheduler → Collector → Processor → Database (UPDATE)
```

### 3. Analyse
```
Database → Analytics → Aggregator → Export (CSV/JSON)
```

### 4. Consultation Web
```
Browser → FastAPI → Database → Analytics → JSON/HTML Response → Browser
```

## 🔐 Sécurité

- **Clés API** : Stockées dans `.env`, jamais commitées
- **Connexion DB** : Credentials dans variables d'environnement
- **Rate Limiting** : Respect des limites API
- **Validation** : Toutes les données validées avant insertion

## 📊 Performance

- **Index** : Sur toutes les clés étrangères et colonnes de recherche
- **Vues matérialisées** : Pour les agrégations fréquentes
- **Connection Pooling** : SQLAlchemy avec pool de connexions
- **Batch Inserts** : Insertions par lots pour performance

## 🧪 Tests

```
tests/
├── unit/
│   ├── test_collectors.py
│   ├── test_processors.py
│   └── test_models.py
├── integration/
│   ├── test_api_integration.py
│   └── test_database.py
└── fixtures/
    └── sample_data.json
```

## 🚀 Déploiement

### Docker
- **Container App** : Python avec toutes les dépendances
- **Container DB** : PostgreSQL
- **docker-compose.yml** : Orchestration des services

### CI/CD
- **GitHub Actions** : Tests automatiques
- **Linting** : Black, flake8, mypy
- **Tests** : pytest avec coverage

