"""Player model."""
from sqlalchemy import Column, Float, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import relationship

from models.base import BaseModel


class Player(BaseModel):
    """Player model."""

    __tablename__ = "players"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100), nullable=False, index=True)
    prenom = Column(String(100), nullable=False, index=True)
    market_value = Column(Float, nullable=True, index=True)  # Valeur marchande
    poste = Column(String(50), nullable=False, index=True)  # Position du joueur
    nationalite = Column(String(100), nullable=True)
    age = Column(Integer, nullable=True)
    club = Column(String(150), nullable=True, index=True)  # Nom du club (au lieu de team_id)
    nb_matchs = Column(Integer, default=0, nullable=False)
    minutes_jouees = Column(Float, default=0.0, nullable=False)
    buts = Column(Integer, default=0, nullable=False)
    passes_decisives = Column(Integer, default=0, nullable=False)
    moyenne_notes = Column(Float, nullable=True)
    
    # Métriques avancées (Expected Goals, Assists, etc.)
    xG = Column(Float, nullable=True)  # Expected Goals
    npxG = Column(Float, nullable=True)  # Non-Penalty Expected Goals
    xA = Column(Float, nullable=True)  # Expected Assists
    xT = Column(Float, nullable=True)  # Expected Threat
    
    # Champs de compatibilité (pour migration progressive)
    team_id = Column(Integer, ForeignKey("teams.id"), nullable=True, index=True)
    api_player_id = Column(Integer, unique=True, nullable=True, index=True)  # ID from external API

    # Relationships (gardé pour compatibilité)
    team = relationship("Team", backref="players")

    def __repr__(self):
        return f"<Player(id={self.id}, nom='{self.nom}', prenom='{self.prenom}')>"
    
    @property
    def name(self):
        """Propriété de compatibilité pour accéder au nom complet."""
        return f"{self.prenom} {self.nom}".strip()
    
    @property
    def position(self):
        """Propriété de compatibilité pour accéder à la position."""
        return self.poste

