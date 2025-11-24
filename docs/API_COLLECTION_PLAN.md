# Plan de Collecte des Données Player via API

## 📊 Mapping Données → APIs

### ✅ Données Déjà Collectables (APIs actuelles)

| Champ | Source API | Status | Notes |
|-------|-----------|--------|-------|
| `nom`, `prenom` | Football-Data.org | ✅ Disponible | Diviser `name` en nom/prenom |
| `poste` | Football-Data.org | ✅ Disponible | Mapping `position` → `poste` |
| `nationalite` | Football-Data.org | ✅ Disponible | Mapping `nationality` → `nationalite` |
| `age` | Football-Data.org | ✅ Disponible | Calculé depuis `dateOfBirth` |
| `club` | Football-Data.org | ✅ Disponible | Via `team.name` |
| `market_value` | API-Football/Transfermarkt | ✅ Disponible | Déjà implémenté |

### 🔄 Données à Collecter (Nouvelles APIs nécessaires)

| Champ | Source API Recommandée | Difficulté | Priorité |
|-------|----------------------|-----------|----------|
| `nb_matchs` | Football-Data.org / API-Football | ⭐ Facile | Haute |
| `minutes_jouees` | API-Football / FootyStats | ⭐⭐ Moyenne | Haute |
| `buts` | Football-Data.org / API-Football | ⭐ Facile | Haute |
| `passes_decisives` | API-Football / FootyStats | ⭐⭐ Moyenne | Haute |
| `moyenne_notes` | API-Football / SofaScore | ⭐⭐⭐ Difficile | Moyenne |
| `xG` | Understat / StatsBomb | ⭐⭐⭐ Difficile | Moyenne |
| `npxG` | Understat / StatsBomb | ⭐⭐⭐ Difficile | Moyenne |
| `xA` | Understat / StatsBomb | ⭐⭐⭐ Difficile | Moyenne |
| `xT` | StatsBomb / Custom | ⭐⭐⭐⭐ Très difficile | Basse |

## 🎯 Stratégie de Collecte

### Phase 1 : Données de Base (Facile) ✅
**APIs : Football-Data.org (gratuite)**

- ✅ Informations joueurs (nom, prénom, poste, nationalité, âge, club)
- ✅ Valeur marchande (via API-Football/Transfermarkt)
- ⏳ Statistiques de matchs (buts, passes décisives) - **À implémenter**

### Phase 2 : Statistiques Détaillées (Moyenne)
**APIs : API-Football (RapidAPI) - Payante mais complète**

- ⏳ Minutes jouées par match
- ⏳ Nombre de matchs joués
- ⏳ Buts et passes décisives détaillés
- ⏳ Notes moyennes (si disponible)

### Phase 3 : Métriques Avancées (Difficile)
**APIs : Understat, StatsBomb, ou APIs spécialisées**

- ⏳ xG (Expected Goals)
- ⏳ npxG (Non-Penalty Expected Goals)
- ⏳ xA (Expected Assists)
- ⏳ xT (Expected Threat)

## 📋 Plan d'Implémentation

### Étape 1 : Collecte des Statistiques de Matchs

**Fichier à créer : `src/collectors/match_statistics.py`**

```python
# Collecter les statistiques de matchs depuis Football-Data.org
# ou API-Football pour obtenir :
# - buts par joueur
# - passes décisives par joueur
# - minutes jouées par joueur
# - nombre de matchs joués
```

**Endpoints à utiliser :**
- Football-Data.org : `/competitions/{league}/matches` → Détails des matchs
- API-Football : `/fixtures/players` → Statistiques par joueur/match

### Étape 2 : Agrégation des Statistiques

**Fichier à créer : `src/processors/player_statistics_aggregator.py`**

```python
# Agréger les statistiques de matchs pour chaque joueur :
# - Somme des buts → buts
# - Somme des passes décisives → passes_decisives
# - Somme des minutes → minutes_jouees
# - Nombre de matchs → nb_matchs
```

### Étape 3 : Collecte des Métriques Avancées

**Fichier à créer : `src/collectors/advanced_metrics.py`**

```python
# Collecter xG, npxG, xA depuis Understat ou StatsBomb
# Nécessite des APIs spécialisées (gratuites ou payantes)
```

## 🔌 APIs Recommandées par Type de Données

### 1. Football-Data.org (Gratuite)
**Utilisation actuelle : ✅**
- Informations de base des joueurs
- Matchs et résultats
- **Limitation :** Pas de statistiques détaillées par joueur/match

### 2. API-Football (RapidAPI) - Payante
**Utilisation actuelle : ✅ (pour market_value)**
- Statistiques détaillées par joueur/match
- Minutes jouées, buts, passes décisives
- Notes moyennes (selon plan)
- **Coût :** ~10-50€/mois selon plan

### 3. Understat (Gratuite avec limitations)
**Utilisation : ⏳ À implémenter**
- xG, npxG, xA pour Premier League
- **Limitation :** Scraping nécessaire (pas d'API officielle)

### 4. StatsBomb (Gratuite pour données publiques)
**Utilisation : ⏳ À implémenter**
- Métriques avancées très détaillées
- **Limitation :** Complexe à intégrer, données limitées

### 5. FootyStats API
**Utilisation : ⏳ À considérer**
- Statistiques joueurs détaillées
- **Coût :** Payant

## 🚀 Ordre d'Implémentation Recommandé

### Sprint 1 : Statistiques de Base (Semaine 1)
1. ✅ Modifier `FootballDataOrgCollector` pour collecter les matchs
2. ✅ Créer `MatchStatisticsCollector` pour extraire stats par joueur
3. ✅ Agréger les statistiques dans `Player` (buts, passes, matchs)

### Sprint 2 : Statistiques Détaillées (Semaine 2)
1. ⏳ Intégrer API-Football pour statistiques détaillées
2. ⏳ Collecter minutes jouées
3. ⏳ Calculer moyenne_notes si disponible

### Sprint 3 : Métriques Avancées (Semaine 3-4)
1. ⏳ Intégrer Understat (scraping) pour xG, npxG, xA
2. ⏳ Ou intégrer StatsBomb si disponible
3. ⏳ Calculer xT (si possible)

## 📝 Commandes CLI à Créer

```bash
# Collecter les statistiques de base
python run.py collect-player-stats

# Collecter les métriques avancées
python run.py collect-advanced-metrics

# Mettre à jour toutes les statistiques
python run.py update-all-stats
```

## ⚠️ Points d'Attention

1. **Rate Limiting** : Respecter les limites de chaque API
2. **Coûts** : API-Football est payante, évaluer le budget
3. **Données Manquantes** : Certaines métriques peuvent ne pas être disponibles pour tous les joueurs
4. **Mise à Jour** : Planifier la fréquence de mise à jour (quotidienne, hebdomadaire)
5. **Fallback** : Prévoir des valeurs par défaut si certaines APIs ne sont pas disponibles

## 🎯 Objectif Final

Avoir un système qui collecte automatiquement :
- ✅ Toutes les données de base (nom, prénom, poste, etc.)
- ✅ Statistiques de matchs (buts, passes, minutes, matchs)
- ✅ Métriques avancées (xG, xA, etc.) si disponibles
- ✅ Mise à jour périodique automatique

