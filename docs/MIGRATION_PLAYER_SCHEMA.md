# Migration du Schéma Player

## Nouveau Schéma

Le modèle `Player` a été mis à jour avec le nouveau schéma suivant :

```sql
CREATE TABLE players (
    id SERIAL PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    prenom VARCHAR(100) NOT NULL,
    market_value FLOAT,
    poste VARCHAR(50) NOT NULL,
    nationalite VARCHAR(100),
    age INT,
    club VARCHAR(150),
    nb_matchs INT DEFAULT 0,
    minutes_jouees FLOAT DEFAULT 0,
    buts INT DEFAULT 0,
    passes_decisives INT DEFAULT 0,
    moyenne_notes FLOAT,
    xG FLOAT,
    npxG FLOAT,
    xA FLOAT,
    xT FLOAT,
    -- Champs de compatibilité (temporaires)
    team_id INTEGER,
    api_player_id INTEGER,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);
```

## Changements

### Anciens champs → Nouveaux champs

- `name` → `nom` + `prenom` (divisé)
- `position` → `poste`
- `nationality` → `nationalite`
- `team_id` → `club` (nom du club en string)
- `date_of_birth` → `age` (calculé)

### Nouveaux champs ajoutés

- `nb_matchs` : Nombre de matchs joués
- `minutes_jouees` : Minutes totales jouées
- `buts` : Nombre de buts
- `passes_decisives` : Nombre de passes décisives
- `moyenne_notes` : Note moyenne du joueur
- `xG` : Expected Goals
- `npxG` : Non-Penalty Expected Goals
- `xA` : Expected Assists
- `xT` : Expected Threat

## Propriétés de compatibilité

Le modèle inclut des propriétés pour faciliter la transition :

- `player.name` → Retourne `"{prenom} {nom}"`
- `player.position` → Retourne `poste`

## Migration

### 1. Exécuter le script de migration

```bash
python scripts/migrate_player_schema.py
```

Ce script :
- Ajoute les nouvelles colonnes
- Migre les données existantes
- Divise `name` en `nom` et `prenom`
- Migre `position` → `poste`
- Migre `nationality` → `nationalite`
- Migre `team.name` → `club`
- Calcule `age` depuis `date_of_birth`

### 2. Mettre à jour le code

Les fichiers suivants doivent être mis à jour pour utiliser les nouveaux champs :

- `src/database/manager.py`
- `src/web/api/routes/players_api.py`
- `src/web/api/routes/analytics.py`
- `src/main.py`
- `src/collectors/api_football.py`
- Templates HTML (si nécessaire)

### 3. Exemple de migration de code

**Avant :**
```python
player.name
player.position
player.nationality
player.team.name
```

**Après :**
```python
player.nom
player.prenom
# ou utiliser la propriété de compatibilité :
player.name  # Retourne "{prenom} {nom}"

player.poste
# ou :
player.position  # Retourne poste

player.nationalite
player.club
```

## Notes importantes

1. Les champs `team_id` et `api_player_id` sont conservés temporairement pour compatibilité
2. La relation `team` est toujours disponible mais `club` (string) est préféré
3. Les propriétés `name` et `position` permettent une transition progressive
4. Après migration complète, les anciens champs peuvent être supprimés

