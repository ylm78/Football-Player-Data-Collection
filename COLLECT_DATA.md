# 📊 Comment Collecter et Voir les Données

## 🚀 Étapes pour voir la liste des joueurs

### 1. Initialiser la base de données

```bash
python scripts/init_db.py
```

Cela crée toutes les tables nécessaires dans PostgreSQL.

### 2. Collecter les données

**Important** : Assurez-vous d'avoir votre clé API dans le fichier `.env` :
```env
FOOTBALL_DATA_API_KEY=votre_cle_ici
```

Puis lancez la collecte :
```bash
python run.py collect
# ou
python src/main.py collect
```

Cette commande va :
- Récupérer les équipes de Premier League
- Récupérer tous les joueurs de ces équipes
- Les stocker dans la base de données

### 3. Voir les joueurs dans l'interface web

```bash
make web
```

Puis ouvrez http://localhost:8078/players

---

## 📝 Commandes Utiles

```bash
# Initialiser la base de données (créer les tables)
python scripts/init_db.py

# Collecter les données
python run.py collect

# Démarrer l'interface web
make web

# Tester la connexion DB
make test-db
```

---

## 🔍 Vérifier les données

### Via l'interface web
- http://localhost:8078/players - Liste des joueurs
- http://localhost:8078/api/players/list - API JSON
- http://localhost:8078/api/analytics/statistics - Statistiques

### Via la base de données
```bash
psql -U user -d football_db

# Compter les joueurs
SELECT COUNT(*) FROM players;

# Voir quelques joueurs
SELECT name, position, nationality FROM players LIMIT 10;
```

---

## ❓ Problèmes Courants

### "Aucun joueur dans la base de données"
✅ **Solution** : Lancez `python run.py collect` pour collecter les données

### "FOOTBALL_DATA_API_KEY not set"
✅ **Solution** : Ajoutez votre clé API dans le fichier `.env`

### "Failed to connect to database"
✅ **Solution** : Vérifiez que PostgreSQL est démarré (`docker-compose up -d postgres`)

---

**C'est tout ! Une fois les données collectées, elles apparaîtront automatiquement dans l'interface web ! 🎉**

