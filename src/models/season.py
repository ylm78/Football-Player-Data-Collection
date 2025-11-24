"""Season model."""
from sqlalchemy import Boolean, Column, Date, Integer, String

from models.base import BaseModel


class Season(BaseModel):
    """Season model."""

    __tablename__ = "seasons"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False, index=True)  # "2025/2026"
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    def __repr__(self):
        return f"<Season(id={self.id}, name='{self.name}')>"

