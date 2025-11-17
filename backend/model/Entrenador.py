from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from backend.model import Base


class Entrenador(Base):
    __tablename__ = "Entrenador"
    __table_args__ = {"schema": "public"}

    id_persona_entrenador = Column(
        Integer,
        ForeignKey("public.Persona.id_persona"),
        primary_key=True,
        unique=True,
        nullable=False,
    )

    # Relaciones
    persona = relationship("Persona", backref="entrenador")

