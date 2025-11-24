#!/bin/bash
# Script pour créer l'utilisateur et la base de données PostgreSQL

echo "🔧 Configuration de PostgreSQL..."

# Vérifier si on utilise Docker
if docker ps | grep -q football_db; then
    echo "✅ PostgreSQL Docker détecté"
    echo "L'utilisateur 'user' devrait déjà exister dans Docker"
    echo "Testez avec: docker exec football_db psql -U user -d football_db -c 'SELECT 1;'"
else
    echo "📝 Configuration pour PostgreSQL local..."
    
    # Demander les credentials
    read -p "Nom d'utilisateur PostgreSQL (défaut: postgres): " DB_USER
    DB_USER=${DB_USER:-postgres}
    
    read -sp "Mot de passe PostgreSQL: " DB_PASSWORD
    echo
    
    read -p "Nom de la base de données (défaut: football_db): " DB_NAME
    DB_NAME=${DB_NAME:-football_db}
    
    # Créer l'utilisateur et la base de données
    psql -U postgres <<EOF
CREATE USER ${DB_USER} WITH PASSWORD '${DB_PASSWORD}';
CREATE DATABASE ${DB_NAME} OWNER ${DB_USER};
GRANT ALL PRIVILEGES ON DATABASE ${DB_NAME} TO ${DB_USER};
\q
EOF
    
    echo "✅ Utilisateur et base de données créés!"
    echo "Mettez à jour votre .env avec:"
    echo "DB_USER=${DB_USER}"
    echo "DB_PASSWORD=${DB_PASSWORD}"
    echo "DB_NAME=${DB_NAME}"
fi

