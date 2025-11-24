# Interface Web - Documentation

## 🌐 Vue d'Ensemble

L'interface web permet de consulter et visualiser les données collectées via un navigateur web, sans avoir besoin d'accéder directement à la base de données PostgreSQL.

## 🏗️ Architecture Web

### Stack Technique
- **Backend** : FastAPI (framework web moderne et performant)
- **Templates** : Jinja2 (moteur de templates Python)
- **Frontend** : HTML5, CSS3, JavaScript (vanilla)
- **Serveur** : Uvicorn (serveur ASGI)

### Structure

```
src/web/
├── app.py                 # Application FastAPI principale
├── api/
│   ├── routes/           # Endpoints API REST
│   └── schemas.py        # Modèles Pydantic pour les réponses
├── templates/            # Templates HTML (Jinja2)
│   ├── base.html         # Template de base
│   ├── index.html        # Page d'accueil
│   ├── players.html      # Liste des joueurs (à créer)
│   └── player_detail.html # Détails d'un joueur (à créer)
└── static/               # Fichiers statiques
    ├── css/
    │   └── style.css     # Styles CSS
    ├── js/
    │   └── main.js       # JavaScript principal
    └── images/           # Images (à ajouter)
```

## 🚀 Démarrage

### Développement Local

```bash
# Option 1 : Avec Makefile
make web

# Option 2 : Avec uvicorn directement
uvicorn src.web.app:app --reload --host 0.0.0.0 --port 8078

# Option 3 : Avec Python
python src/web/app.py
```

### Avec Docker

```bash
# Démarrer tous les services
docker-compose up -d

# Accéder à l'interface web
# http://localhost:8078
```

## 📍 URLs Disponibles

- **`/`** : Page d'accueil / Dashboard
- **`/health`** : Health check (JSON)
- **`/docs`** : Documentation API interactive (Swagger UI)
- **`/redoc`** : Documentation API alternative (ReDoc)
- **`/api/*`** : Endpoints API REST (à implémenter)

## 🎨 Pages Web

### Page d'Accueil (`/`)
- Vue d'ensemble des statistiques
- Cartes avec métriques clés
- Liens vers les différentes sections
- Design moderne et responsive

### Pages à Créer (Sprint 6)
- **`/players`** : Liste des joueurs avec filtres et recherche
- **`/players/{id}`** : Détails d'un joueur spécifique
- **`/analytics`** : Analyses et visualisations
- **`/teams`** : Liste des équipes

## 🔌 API REST

### Endpoints Prévus

#### Joueurs
- `GET /api/players` - Liste des joueurs (avec pagination)
- `GET /api/players/{id}` - Détails d'un joueur
- `GET /api/players/top?limit=50` - Top N joueurs les plus dangereux
- `GET /api/players/search?q=nom` - Recherche de joueurs

#### Équipes
- `GET /api/teams` - Liste des équipes
- `GET /api/teams/{id}` - Détails d'une équipe
- `GET /api/teams/{id}/players` - Joueurs d'une équipe

#### Analyses
- `GET /api/analytics/danger-score` - Classement par danger score
- `GET /api/analytics/statistics` - Statistiques globales
- `GET /api/analytics/trends` - Tendances et évolutions

### Format des Réponses

Toutes les réponses API sont au format JSON avec la structure suivante :

```json
{
  "data": [...],
  "total": 100,
  "limit": 50,
  "offset": 0
}
```

## 🎯 Fonctionnalités

### Actuelles (Sprint 0)
- ✅ Structure de base FastAPI
- ✅ Page d'accueil avec template
- ✅ Système de templates Jinja2
- ✅ Fichiers statiques (CSS, JS)
- ✅ Health check endpoint

### À Implémenter (Sprint 6)
- [ ] Endpoints API complets
- [ ] Pages de liste des joueurs
- [ ] Page de détails d'un joueur
- [ ] Recherche et filtres
- [ ] Graphiques et visualisations
- [ ] Pagination
- [ ] Responsive design complet

## 🎨 Design

### Style Actuel
- Design moderne et épuré
- Palette de couleurs : Gradient violet/bleu
- Responsive (mobile-friendly)
- Navigation claire

### Améliorations Futures
- Graphiques interactifs (Chart.js)
- Animations et transitions
- Mode sombre
- Export de données depuis l'interface

## 🔒 Sécurité

### Actuelle
- Pas d'authentification (pour le moment)
- Accès public à l'interface

### Futures Améliorations
- Authentification optionnelle
- Rate limiting sur l'API
- CORS configuré
- Validation des entrées utilisateur

## 📊 Performance

### Optimisations
- Templates Jinja2 mis en cache
- Fichiers statiques servis efficacement
- Pagination pour les grandes listes
- Index de base de données optimisés

## 🧪 Tests

### À Créer
- Tests unitaires pour les endpoints API
- Tests d'intégration pour les routes
- Tests E2E pour l'interface web
- Tests de performance

## 📝 Notes de Développement

### Pour Ajouter une Nouvelle Page

1. Créer le template HTML dans `src/web/templates/`
2. Ajouter la route dans `src/web/app.py`
3. Créer l'endpoint API si nécessaire dans `src/web/api/routes/`
4. Ajouter le lien dans la navigation (`base.html`)

### Pour Ajouter un Endpoint API

1. Créer le schéma Pydantic dans `src/web/api/schemas.py`
2. Créer la route dans `src/web/api/routes/`
3. Importer et inclure le router dans `src/web/app.py`
4. Documenter dans la docstring

## 🚀 Déploiement

### Production
- Utiliser un serveur ASGI (Uvicorn avec workers)
- Configurer un reverse proxy (Nginx)
- Activer HTTPS
- Configurer les variables d'environnement

### Docker
- Service `web` dans `docker-compose.yml`
- Port 8078 exposé (configurable via WEB_PORT dans .env)
- Hot reload en développement

