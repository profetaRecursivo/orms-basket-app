from sqlalchemy import Column, Integer, Date, ForeignKey
from sqlalchemy.orm import relationship
from backend.model import Base


class Partido(Base):
    __tablename__ = "Partido"
    __table_args__ = {"schema": "public"}

    id_equipo1 = Column(
        Integer, ForeignKey("public.Equipo.id_equipo"), primary_key=True, nullable=False
    )
    id_equipo2 = Column(
        Integer, ForeignKey("public.Equipo.id_equipo"), primary_key=True, nullable=False
    )
    fecha = Column(Date, primary_key=True, nullable=False)

    # Relaciones
    equipo1 = relationship(
        "Equipo", foreign_keys=[id_equipo1], backref="partidos_local"
    )
    equipo2 = relationship(
        "Equipo", foreign_keys=[id_equipo2], backref="partidos_visitante"
    )

