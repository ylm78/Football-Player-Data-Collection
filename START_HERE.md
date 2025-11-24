# 🚀 Guide de Démarrage Rapide

## ✅ Étapes pour démarrer (5 minutes)

### 1. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 2. Configurer PostgreSQL

**Option A : Avec Docker (recommandé)**
```bash
docker-compose up -d postgres
```

**Option B : PostgreSQL local**
```bash
# Créer la base de données
createdb football_db
```

### 3. Créer le fichier .env

```bash
# Copier le template
cp env.template .env

# Éditer .env et ajouter VOS CLÉS API
nano .env  # ou utiliser votre éditeur préféré
```

**Dans le fichier .env, modifiez uniquement :**
- `FOOTBALL_DATA_API_KEY=votre_cle_ici` (obtenez-la sur https://www.football-data.org/)
- `DB_USER=votre_user` (si différent de "user")
- `DB_PASSWORD=votre_password` (si différent de "password")
- `DB_NAME=football_db` (si différent)

### 4. Tester la connexion à la base de données

```bash
make test-db
# ou
python src/test_db.py
```

Vous devriez voir : `✅ Connexion à la base OK !`

### 5. Démarrer l'interface web

```bash
make web
# ou
python run_web.py
```

Puis ouvrez votre navigateur : **http://localhost:8078**

---

## 📝 Obtenir une clé API

### Football-Data.org (Gratuit, recommandé pour débuter)

1. Aller sur https://www.football-data.org/
2. Cliquer sur "Sign Up" (gratuit)
3. Confirmer votre email
4. Copier votre clé API (X-Auth-Token)
5. L'ajouter dans `.env` : `FOOTBALL_DATA_API_KEY=votre_cle`

---

## 🎯 Commandes Utiles

```bash
# Tester la base de données
make test-db

# Démarrer l'interface web
make web

# Lancer la collecte de données (quand implémenté)
python run.py collect

# Voir l'aide
python run.py --help
```

---

## ❓ Problèmes Courants

### Erreur "ModuleNotFoundError: No module named 'config'"
✅ **Solution** : Utilisez les scripts `run.py` ou `run_web.py` qui configurent automatiquement le PYTHONPATH

### Erreur de connexion à la base de données
✅ **Vérifiez** :
- PostgreSQL est démarré : `docker-compose ps` ou `pg_isready`
- Les credentials dans `.env` sont corrects
- La base de données existe : `psql -l | grep football_db`

### Erreur "Port 8078 already in use"
✅ **Solution** : Changez le port dans `.env` (WEB_PORT=8079) ou arrêtez l'autre processus

---

## 📚 Prochaines Étapes

Une fois que tout fonctionne :
1. Lire [docs/SPRINTS.md](docs/SPRINTS.md) pour voir la roadmap
2. Commencer le Sprint 1 : Modèles de données
3. Implémenter la collecte de données (Sprint 2)

---

**C'est tout ! Vous êtes prêt à développer 🎉**

