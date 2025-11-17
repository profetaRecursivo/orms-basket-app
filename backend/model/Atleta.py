from sqlalchemy import Column, Integer, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from backend.model import Base


class Atleta(Base):
    __tablename__ = "Atleta"
    __table_args__ = {"schema": "public"}

    id_persona = Column(
        Integer,
        ForeignKey("public.Persona.id_persona"),
        primary_key=True,
        unique=True,
        nullable=False,
    )
    altura = Column(Numeric(5, 2))
    peso_kg = Column(Numeric(5, 2))

    # Relaciones
    persona = relationship("Persona", backref="atleta")

