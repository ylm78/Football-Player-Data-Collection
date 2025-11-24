# ⚡ Configuration Rapide - 3 Étapes

## ✅ Étape 1 : Installer les dépendances

```bash
pip install -r requirements.txt
```

## ✅ Étape 2 : Configurer PostgreSQL

**Option A - Docker (recommandé) :**
```bash
docker-compose up -d postgres
```

**Option B - PostgreSQL local :**
```bash
createdb football_db
```

## ✅ Étape 3 : Créer .env et ajouter vos clés API

```bash
cp env.template .env
```

**Éditez `.env` et modifiez UNIQUEMENT :**
```env
FOOTBALL_DATA_API_KEY=votre_cle_api_ici
```

*(Les autres valeurs par défaut fonctionnent si vous utilisez Docker)*

---

## 🚀 Tester que tout fonctionne

```bash
# Tester la connexion DB
make test-db

# Démarrer l'interface web
make web
```

Ouvrez **http://localhost:8078** dans votre navigateur !

---

## 📝 Obtenir une clé API

1. Aller sur https://www.football-data.org/
2. S'inscrire (gratuit)
3. Copier votre clé API
4. L'ajouter dans `.env`

**C'est tout ! 🎉**

