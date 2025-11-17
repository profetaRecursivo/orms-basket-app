from sqlalchemy import Column, Integer, Date, ForeignKey
from sqlalchemy.orm import relationship
from backend.model import Base


class AsignacionEntrenador(Base):
    __tablename__ = "AsignacionEntrenador"
    __table_args__ = {"schema": "public"}

    id_persona_atleta = Column(
        Integer,
        ForeignKey("public.Atleta.id_persona"),
        primary_key=True,
        nullable=False,
    )
    id_persona_entrenador = Column(
        Integer,
        ForeignKey("public.Entrenador.id_persona_entrenador"),
        primary_key=True,
        nullable=False,
    )
    fecha_inicio = Column(Date, primary_key=True, nullable=False)

    # Relaciones
    atleta = relationship("Atleta", backref="asignaciones_entrenador")
    entrenador = relationship("Entrenador", backref="atletas_asignados")

